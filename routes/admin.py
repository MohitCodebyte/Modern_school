import os
import uuid
import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from models import db, Admin, Announcement, NewsPost, Faculty, ReportCard, SubjectScore

admin_bp = Blueprint('admin', __name__)

ALLOWED_IMAGE_EXTENSIONS = {'jpg', 'jpeg', 'png', 'webp'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'webm', 'mov'}


def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions


def save_upload(file, folder_name, allowed_extensions):
    if not file or file.filename == '':
        return None
    if not allowed_file(file.filename, allowed_extensions):
        return None

    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{uuid.uuid4().hex[:10]}_{secure_filename(file.filename)}"
    upload_dir = os.path.join(current_app.static_folder, 'uploads', folder_name)
    os.makedirs(upload_dir, exist_ok=True)
    
    file_path = os.path.join(upload_dir, filename)
    file.save(file_path)
    return f"/static/uploads/{folder_name}/{filename}"


# --------------------------------------------------------------------------
# Authentication Routes
# --------------------------------------------------------------------------
@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            login_user(admin)
            flash('Logged in successfully.', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('admin.dashboard'))
        else:
            flash('Invalid credentials. Please verify your login details.', 'error')

    return render_template('login.html')


@admin_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin.login'))


# --------------------------------------------------------------------------
# Dashboard Overview & Content Management Routes
# --------------------------------------------------------------------------
@admin_bp.route('/dashboard')
@login_required
def dashboard():
    stats = {
        'announcements_count': Announcement.query.filter_by(is_active=True).count(),
        'news_count': NewsPost.query.count(),
        'faculty_count': Faculty.query.count(),
        'scores_count': ReportCard.query.count()
    }
    recent_announcements = Announcement.query.order_by(Announcement.created_at.desc()).limit(5).all()
    recent_news = NewsPost.query.order_by(NewsPost.published_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', stats=stats, announcements=recent_announcements, news=recent_news)


# --- Announcements Management ---
@admin_bp.route('/dashboard/announcements', methods=['GET', 'POST'])
@login_required
def manage_announcements():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        message = request.form.get('message', '').strip()
        is_active = 'is_active' in request.form
        expires_at_str = request.form.get('expires_at', '').strip()

        expires_at = None
        if expires_at_str:
            try:
                expires_at = datetime.datetime.strptime(expires_at_str, '%Y-%m-%d')
            except ValueError:
                pass

        if title and message:
            announcement = Announcement(
                title=title,
                message=message,
                is_active=is_active,
                expires_at=expires_at
            )
            db.session.add(announcement)
            db.session.commit()
            flash('Announcement created successfully.', 'success')
        else:
            flash('Title and message are required.', 'error')
            
        return redirect(url_for('admin.manage_announcements'))

    announcements = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return render_template('admin/announcements.html', announcements=announcements)


@admin_bp.route('/dashboard/announcements/toggle/<int:ann_id>', methods=['POST'])
@login_required
def toggle_announcement(ann_id):
    announcement = Announcement.query.get_or_404(ann_id)
    announcement.is_active = not announcement.is_active
    db.session.commit()
    flash(f"Announcement '{announcement.title}' status updated.", 'info')
    return redirect(url_for('admin.manage_announcements'))


@admin_bp.route('/dashboard/announcements/delete/<int:ann_id>', methods=['POST'])
@login_required
def delete_announcement(ann_id):
    announcement = Announcement.query.get_or_404(ann_id)
    db.session.delete(announcement)
    db.session.commit()
    flash('Announcement deleted successfully.', 'info')
    return redirect(url_for('admin.manage_announcements'))


# --- News & Media Management ---
@admin_bp.route('/dashboard/news', methods=['GET', 'POST'])
@login_required
def manage_news():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        video_url = request.form.get('video_url', '').strip()
        is_published = 'is_published' in request.form

        # Handle image file upload
        image_file = request.files.get('image')
        image_url = save_upload(image_file, 'news', ALLOWED_IMAGE_EXTENSIONS) if image_file else None

        # Handle video file upload if provided
        video_file = request.files.get('video_file')
        if video_file and video_file.filename != '':
            uploaded_video = save_upload(video_file, 'videos', ALLOWED_VIDEO_EXTENSIONS)
            if uploaded_video:
                video_url = uploaded_video

        if title and content:
            news_post = NewsPost(
                title=title,
                content=content,
                image_url=image_url,
                video_url=video_url if video_url else None,
                is_published=is_published
            )
            db.session.add(news_post)
            db.session.commit()
            flash('News post created successfully.', 'success')
        else:
            flash('Title and content are required.', 'error')

        return redirect(url_for('admin.manage_news'))

    news_posts = NewsPost.query.order_by(NewsPost.published_at.desc()).all()
    return render_template('admin/news.html', news_posts=news_posts)


@admin_bp.route('/dashboard/news/delete/<int:post_id>', methods=['POST'])
@login_required
def delete_news(post_id):
    post = NewsPost.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('News post deleted.', 'info')
    return redirect(url_for('admin.manage_news'))


# --- Faculty Management ---
@admin_bp.route('/dashboard/faculty', methods=['GET', 'POST'])
@login_required
def manage_faculty():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        role = request.form.get('role', '').strip()
        bio = request.form.get('bio', '').strip()
        department = request.form.get('department', '').strip()
        display_order = request.form.get('display_order', 0, type=int)

        photo_file = request.files.get('photo')
        photo_url = save_upload(photo_file, 'faculty', ALLOWED_IMAGE_EXTENSIONS) if photo_file else None

        if name and role and bio and department:
            member = Faculty(
                name=name,
                role=role,
                bio=bio,
                department=department,
                photo_url=photo_url,
                display_order=display_order
            )
            db.session.add(member)
            db.session.commit()
            flash('Faculty member added successfully.', 'success')
        else:
            flash('All required fields must be completed.', 'error')

        return redirect(url_for('admin.manage_faculty'))

    faculty_list = Faculty.query.order_by(Faculty.display_order.asc(), Faculty.name.asc()).all()
    return render_template('admin/faculty.html', faculty_list=faculty_list)


@admin_bp.route('/dashboard/faculty/delete/<int:member_id>', methods=['POST'])
@login_required
def delete_faculty(member_id):
    member = Faculty.query.get_or_404(member_id)
    db.session.delete(member)
    db.session.commit()
    flash('Faculty member deleted.', 'info')
    return redirect(url_for('admin.manage_faculty'))


# --- Student Report Cards Management (Multi-Subject Flow) ---
@admin_bp.route('/dashboard/scores', methods=['GET', 'POST'])
@login_required
def manage_scores():
    edit_card_id = request.args.get('edit_id', type=int)
    edit_card = ReportCard.query.get(edit_card_id) if edit_card_id else None

    if request.method == 'POST':
        card_id = request.form.get('card_id', type=int)
        student_name = request.form.get('student_name', '').strip()
        roll_number = request.form.get('roll_number', '').strip()
        grade_class = request.form.get('grade_class', '').strip()
        term = request.form.get('term', '').strip()
        date_issue_str = request.form.get('date_of_issue', '').strip()
        remarks = request.form.get('remarks', '').strip()

        # Dynamic array parameters for subjects
        subject_names = request.form.getlist('subject_name[]')
        max_marks_list = request.form.getlist('max_marks[]')
        obtained_marks_list = request.form.getlist('obtained_marks[]')

        date_of_issue = datetime.date.today()
        if date_issue_str:
            try:
                date_of_issue = datetime.datetime.strptime(date_issue_str, '%Y-%m-%d').date()
            except ValueError:
                pass

        if student_name and roll_number and grade_class and term:
            if card_id:
                # Update existing ReportCard
                report_card = ReportCard.query.get_or_404(card_id)
                report_card.student_name = student_name
                report_card.roll_number = roll_number
                report_card.grade_class = grade_class
                report_card.term = term
                report_card.date_of_issue = date_of_issue
                report_card.remarks = remarks if remarks else None

                # Remove existing SubjectScore records to replace with new set
                SubjectScore.query.filter_by(report_card_id=card_id).delete()
            else:
                # Create new ReportCard
                report_card = ReportCard(
                    student_name=student_name,
                    roll_number=roll_number,
                    grade_class=grade_class,
                    term=term,
                    date_of_issue=date_of_issue,
                    remarks=remarks if remarks else None
                )
                db.session.add(report_card)

            db.session.flush()  # Assign report_card.id

            # Add linked SubjectScore records
            for i in range(len(subject_names)):
                s_name = subject_names[i].strip()
                if not s_name:
                    continue
                try:
                    m_marks = float(max_marks_list[i]) if i < len(max_marks_list) else 100.0
                except (ValueError, TypeError):
                    m_marks = 100.0

                try:
                    o_marks = float(obtained_marks_list[i]) if i < len(obtained_marks_list) else 0.0
                except (ValueError, TypeError):
                    o_marks = 0.0

                subject_score = SubjectScore(
                    report_card_id=report_card.id,
                    subject_name=s_name,
                    max_marks=m_marks,
                    obtained_marks=o_marks
                )
                subject_score.grade = subject_score.calculate_grade()
                db.session.add(subject_score)

            db.session.commit()
            flash(f"Report card for '{student_name}' saved successfully.", 'success')
            return redirect(url_for('admin.manage_scores'))
        else:
            flash('Student name, roll number, class, and term are required.', 'error')

    search_query = request.args.get('q', '').strip()
    query = ReportCard.query
    if search_query:
        query = query.filter(
            (ReportCard.student_name.ilike(f"%{search_query}%")) |
            (ReportCard.roll_number.ilike(f"%{search_query}%")) |
            (ReportCard.grade_class.ilike(f"%{search_query}%"))
        )
    report_cards = query.order_by(ReportCard.created_at.desc()).all()

    return render_template('admin/scores.html', report_cards=report_cards, search_query=search_query, edit_card=edit_card)


@admin_bp.route('/dashboard/scores/delete/<int:card_id>', methods=['POST'])
@login_required
def delete_score(card_id):
    card = ReportCard.query.get_or_404(card_id)
    db.session.delete(card)
    db.session.commit()
    flash(f"Report card for '{card.student_name}' deleted.", 'info')
    return redirect(url_for('admin.manage_scores'))
