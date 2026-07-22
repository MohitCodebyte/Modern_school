import os
import re
import datetime
from dotenv import load_dotenv
from flask import Flask, render_template, jsonify, request, send_from_directory, flash, redirect, url_for
from flask_migrate import Migrate
from flask_login import LoginManager

load_dotenv()

from models import db, Admin, Announcement, NewsPost, Faculty, ReportCard, SubjectScore
from routes.admin import admin_bp
from routes.campus import campus_bp
from routes.academics import academics_bp
from routes.admissions import admissions_bp
from routes.faculty import faculty_bp
from routes.community import community_bp

def ensure_database_exists(db_uri):
    """Automatically create MySQL database if it does not exist."""
    if not db_uri or not ('mysql' in db_uri or 'pymysql' in db_uri):
        return
    try:
        from urllib.parse import urlparse, unquote
        parsed = urlparse(db_uri)
        db_name = parsed.path.lstrip('/')
        if not db_name:
            return
        
        user = unquote(parsed.username) if parsed.username else 'root'
        password = unquote(parsed.password) if parsed.password else ''
        host = parsed.hostname or 'localhost'
        port = parsed.port or 3306
        
        import pymysql
        conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            charset='utf8mb4'
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
            conn.commit()
            print(f"[Database Init] Automatically verified database '{db_name}' exists.")
        finally:
            conn.close()
    except Exception as e:
        print(f"[Database Init Warning] Unable to auto-create database: {e}")


app = Flask(__name__)

# Config
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'excellence_academy_super_secret_key_2026')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql+pymysql://root:2306@localhost:3306/school_management_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # Max 50MB upload limit

# Security Cookie Settings
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

db.init_app(app)
migrate = Migrate(app, db)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'admin.login'
login_manager.login_message = 'Please log in to access the Admin Dashboard.'
login_manager.login_message_category = 'warning'


@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))


# Register Blueprints
app.register_blueprint(admin_bp)
app.register_blueprint(campus_bp)
app.register_blueprint(academics_bp)
app.register_blueprint(admissions_bp)
app.register_blueprint(faculty_bp)
app.register_blueprint(community_bp)

# Context Processor for Global Announcement Banner
@app.context_processor
def inject_global_data():
    active_announcements = Announcement.query.filter_by(is_active=True)\
        .order_by(Announcement.created_at.desc()).all()
    # Filter out expired ones in python for reliability
    valid_announcements = [a for a in active_announcements if a.is_currently_valid()]
    return dict(active_announcements=valid_announcements)


# ONE-LINE CONFIGURATION FOR SCROLL-DRIVEN SEQUENCES
SEQUENCE_FOLDERS = [
    {
        "key": "school",
        "title": "Our Campus",
        "tagline": "Architectural Elegance & Natural Sanctuary",
        "folder": "school",
        "description": "50 acres of sustainable architectural elegance, advanced research suites, and serene natural landscaping.",
        "stats": [
            {"value": "50+", "label": "Acres Campus"},
            {"value": "100%", "label": "Solar-Powered"},
            {"value": "24/7", "label": "Smart Security"}
        ],
        "cta": "Explore Campus"
    },
    {
        "key": "canteen",
        "title": "Dining & Nutrition",
        "tagline": "Nourishing Body, Mind & Spirit",
        "folder": "canteen",
        "description": "Nutritional excellence featuring farm-to-table organic menus crafted daily by executive chefs in zero-waste kitchens.",
        "stats": [
            {"value": "100%", "label": "Organic Produce"},
            {"value": "3", "label": "Chef Dining Halls"},
            {"value": "Zero", "label": "Processed Sugar"}
        ],
        "cta": "View Nutrition"
    },
    {
        "key": "sports",
        "title": "Sports Complex",
        "tagline": "Fostering Discipline, Endurance & Honor",
        "folder": "sports",
        "description": "Championship-grade athletic complexes, heated aquatic centers, and high-performance training arenas.",
        "stats": [
            {"value": "15+", "label": "Varsity Sports"},
            {"value": "Olympic", "label": "Grade Arena"},
            {"value": "42", "label": "State Titles"}
        ],
        "cta": "Discover Athletics"
    },
    {
        "key": "auditorium",
        "title": "Auditorium & Arts",
        "tagline": "Where Visionaries Take Center Stage",
        "folder": "auditorium",
        "description": "A 1,200-seat acoustic masterpiece equipped with spatial audio, digital laser projection, and orchestra facilities.",
        "stats": [
            {"value": "1,200", "label": "Seating Capacity"},
            {"value": "Spatial", "label": "Acoustic Audio"},
            {"value": "50+", "label": "Annual Shows"}
        ],
        "cta": "Explore Fine Arts"
    }
]


def natural_sort_key(s):
    """Sort strings containing numbers in natural human order."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]


@app.route('/')
def home():
    """Render the main single-page Apple-style scrollytelling home page with dynamic DB data."""
    faculty_members = Faculty.query.order_by(Faculty.display_order.asc(), Faculty.name.asc()).all()
    latest_news = NewsPost.query.filter_by(is_published=True).order_by(NewsPost.published_at.desc()).limit(3).all()
    return render_template('index.html', sequence_folders=SEQUENCE_FOLDERS, faculty_members=faculty_members, latest_news=latest_news)


@app.route('/news')
def news_list():
    """Public News & Updates grid page."""
    posts = NewsPost.query.filter_by(is_published=True).order_by(NewsPost.published_at.desc()).all()
    return render_template('news.html', news_posts=posts)


@app.route('/news/<int:post_id>')
def news_detail(post_id):
    """Detail view for a news post."""
    post = NewsPost.query.get_or_404(post_id)
    if not post.is_published:
        flash("This news post is not available.", "warning")
        return redirect(url_for('news_list'))
    return render_template('news_detail.html', post=post)


@app.route('/announcements')
def announcements_list():
    """Public Announcements feed page."""
    all_active = Announcement.query.filter_by(is_active=True).order_by(Announcement.created_at.desc()).all()
    valid_announcements = [a for a in all_active if a.is_currently_valid()]
    return render_template('announcements.html', announcements=valid_announcements)


@app.route('/scorecard', methods=['GET', 'POST'])
def scorecard_lookup():
    """Public lookup page for parents/students requiring Student Name and Roll Number."""
    report_cards = None
    searched = False
    student_name = ""
    student_id = ""

    if request.method == 'POST':
        student_name = request.form.get('student_name', '').strip()
        student_id = request.form.get('student_id', '').strip()
        searched = True

        if student_name and student_id:
            # Query ReportCard table requiring Roll Number & Student Name match
            report_cards = ReportCard.query.filter(
                ReportCard.roll_number.ilike(f"%{student_id.strip()}%"),
                ReportCard.student_name.ilike(f"%{student_name.strip()}%")
            ).order_by(ReportCard.created_at.desc()).all()
        else:
            flash("Please provide both Student Name and Roll Number / Student ID.", "warning")

    return render_template('scorecard.html', report_cards=report_cards, searched=searched, student_name=student_name, student_id=student_id)


@app.route('/robots.txt')
def robots_txt():
    return send_from_directory(app.static_folder, 'robots.txt')


@app.route('/api/sequence-config')
def get_sequence_config():
    """Return the sequence folder configuration for frontend initialization."""
    return jsonify(SEQUENCE_FOLDERS)


@app.route('/api/frames/<folder_key>')
def get_folder_frames(folder_key):
    """Dynamically scan the static image folder and return sorted frame URLs."""
    target_config = next((item for item in SEQUENCE_FOLDERS if item["key"] == folder_key), None)
    folder_name = target_config["folder"] if target_config else folder_key
    
    dir_path = os.path.join(app.static_folder, 'images', folder_name)
    
    if not os.path.exists(dir_path):
        return jsonify({"error": f"Folder '{folder_name}' not found", "frames": []}), 404
        
    valid_extensions = ('.jpg', '.jpeg', '.png', '.webp')
    filenames = [f for f in os.listdir(dir_path) if f.lower().endswith(valid_extensions)]
    filenames.sort(key=natural_sort_key)
    
    frame_urls = [f"/static/images/{folder_name}/{name}" for name in filenames]
    
    return jsonify({
        "folder_key": folder_key,
        "count": len(frame_urls),
        "frames": frame_urls
    })


@app.route('/api/contact', methods=['POST'])
def handle_contact():
    """Handle contact form submissions."""
    data = request.get_json() or request.form
    name = data.get('name', 'Anonymous')
    email = data.get('email', '')
    subject = data.get('subject', 'General Inquiry')
    message = data.get('message', '')
    
    app.logger.info(f"Contact Submission from {name} ({email}) - Subject: {subject}\nMessage: {message}")
    
    return jsonify({
        "status": "success",
        "message": "Thank you for contacting Excellence Academy. Our admissions office will reach out shortly."
    })


if __name__ == '__main__':
    with app.app_context():
        try:
            ensure_database_exists(app.config['SQLALCHEMY_DATABASE_URI'])
            db.create_all()
        except Exception as err:
            print(f"[Database Error] Could not connect to MySQL server or create tables: {err}")
    app.run(debug=True, port=5000)

