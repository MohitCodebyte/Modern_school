import os
import datetime
from dotenv import load_dotenv
from app import app, ensure_database_exists
from models import db, Admin, Announcement, NewsPost, Faculty, ReportCard, SubjectScore

load_dotenv()

def seed_database():
    with app.app_context():
        # Ensure target database exists before schema creation
        ensure_database_exists(app.config['SQLALCHEMY_DATABASE_URI'])
        # Drop old tables and recreate schema cleanly
        db.drop_all()
        db.create_all()

        admin_user = os.getenv('ADMIN_USERNAME', 'admin')
        admin_pass = os.getenv('ADMIN_PASSWORD', 'ExcellenceAdmin2026!')

        # Seed Admin User
        admin = Admin(username=admin_user)
        admin.set_password(admin_pass)
        db.session.add(admin)
        print(f"[Seed] Created admin user: '{admin_user}'")

        # Seed Default Announcement
        announcement = Announcement(
            title="Admissions Open 2026-2027",
            message="Applications for Academic Year 2026-2027 are officially open. Priority deadline for international & scholarship applicants: December 15, 2026.",
            is_active=True
        )
        db.session.add(announcement)
        print("[Seed] Created default active announcement.")

        # Seed Default Faculty Members
        faculty_list = [
            Faculty(
                name="Dr. Eleanor Vance",
                role="Dean of STEM & Physics",
                bio="Ph.D. Astrophysics (MIT). Former NASA researcher passionate about quantum physics and student observatories.",
                department="STEM",
                display_order=1
            ),
            Faculty(
                name="Prof. Marcus Sterling",
                role="Head of Humanities",
                bio="M.A. Oxford University. Published author encouraging deep Socratic debate and articulate prose.",
                department="Humanities",
                display_order=2
            ),
            Faculty(
                name="Maestra Sophia Chen",
                role="Director of Fine Arts",
                bio="Juilliard School Graduate. Symphony conductor leading our 80-piece student orchestra.",
                department="Arts",
                display_order=3
            ),
            Faculty(
                name="Coach David Thorne",
                role="Athletic Director",
                bio="Former Olympic Pentathlete specializing in high-performance athletic conditioning and character leadership.",
                department="Athletics",
                display_order=4
            )
        ]
        db.session.add_all(faculty_list)

        # Seed Default News Post
        news = NewsPost(
            title="Excellence Academy Wins International Robotics Championship",
            content="Our student robotics team 'Aura-X' secured 1st place at the Global Innovation Summit in Geneva, presenting their solar-powered autonomous environmental sampling rover.",
            is_published=True
        )
        db.session.add(news)

        # Seed Sample Multi-Subject Report Cards
        rc1 = ReportCard(
            student_name="Aria Montgomery",
            roll_number="EA-2026-042",
            grade_class="Class 12 (STEM-A)",
            term="Annual Examination 2025-26",
            date_of_issue=datetime.date(2026, 3, 20),
            remarks="Outstanding academic excellence throughout the term. Demonstrated exemplary leadership in STEM projects."
        )
        db.session.add(rc1)
        db.session.flush()

        subjects1 = [
            SubjectScore(report_card_id=rc1.id, subject_name="Physics & Quantum Mechanics", max_marks=100, obtained_marks=96, grade="A+"),
            SubjectScore(report_card_id=rc1.id, subject_name="Advanced Mathematics & Calculus", max_marks=100, obtained_marks=98, grade="A+"),
            SubjectScore(report_card_id=rc1.id, subject_name="Robotics & Neural Systems", max_marks=100, obtained_marks=95, grade="A+"),
            SubjectScore(report_card_id=rc1.id, subject_name="English Literature & Rhetoric", max_marks=100, obtained_marks=92, grade="A+"),
            SubjectScore(report_card_id=rc1.id, subject_name="Computer Science & Data Structures", max_marks=100, obtained_marks=99, grade="A+")
        ]
        db.session.add_all(subjects1)

        rc2 = ReportCard(
            student_name="Julian Reynolds",
            roll_number="EA-2026-088",
            grade_class="Class 11 (Humanities)",
            term="Annual Examination 2025-26",
            date_of_issue=datetime.date(2026, 3, 20),
            remarks="Excellent analytical writing and critical thinking. Consistent performer across all humanities disciplines."
        )
        db.session.add(rc2)
        db.session.flush()

        subjects2 = [
            SubjectScore(report_card_id=rc2.id, subject_name="World History & Philosophy", max_marks=100, obtained_marks=91, grade="A+"),
            SubjectScore(report_card_id=rc2.id, subject_name="English Literature", max_marks=100, obtained_marks=88, grade="A"),
            SubjectScore(report_card_id=rc2.id, subject_name="Political Science & Ethics", max_marks=100, obtained_marks=93, grade="A+"),
            SubjectScore(report_card_id=rc2.id, subject_name="Economics & Global Trade", max_marks=100, obtained_marks=85, grade="A"),
            SubjectScore(report_card_id=rc2.id, subject_name="Environmental Science", max_marks=100, obtained_marks=89, grade="A")
        ]
        db.session.add_all(subjects2)

        db.session.commit()
        print("[Seed] Successfully initialized multi-subject ReportCard schema & sample data!")

if __name__ == '__main__':
    seed_database()
