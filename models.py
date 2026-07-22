import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class Admin(UserMixin, db.Model):
    __tablename__ = 'admins'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Admin {self.username}>"


class Announcement(db.Model):
    __tablename__ = 'announcements'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=True)

    def is_currently_valid(self):
        if not self.is_active:
            return False
        if self.expires_at and self.expires_at < datetime.datetime.utcnow():
            return False
        return True


class NewsPost(db.Model):
    __tablename__ = 'news_posts'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(500), nullable=True)
    video_url = db.Column(db.String(500), nullable=True)
    published_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, nullable=False)
    is_published = db.Column(db.Boolean, default=True, nullable=False)


class Faculty(db.Model):
    __tablename__ = 'faculty_members'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(150), nullable=False)
    bio = db.Column(db.Text, nullable=False)
    photo_url = db.Column(db.String(500), nullable=True)
    department = db.Column(db.String(100), nullable=False)
    display_order = db.Column(db.Integer, default=0, nullable=False)


class ReportCard(db.Model):
    __tablename__ = 'report_cards'

    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(150), nullable=False)
    roll_number = db.Column(db.String(50), nullable=False, index=True)
    grade_class = db.Column(db.String(50), nullable=False)
    term = db.Column(db.String(100), nullable=False)
    date_of_issue = db.Column(db.Date, default=datetime.date.today, nullable=False)
    remarks = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow, nullable=False)

    # One-to-many relationship with SubjectScore
    subjects = db.relationship('SubjectScore', backref='report_card', lazy=True, cascade='all, delete-orphan')

    @property
    def total_obtained(self):
        return sum(s.obtained_marks for s in self.subjects)

    @property
    def total_max(self):
        return sum(s.max_marks for s in self.subjects)

    @property
    def percentage(self):
        if self.total_max > 0:
            return round((self.total_obtained / self.total_max) * 100, 2)
        return 0.0

    @property
    def division(self):
        pct = self.percentage
        if pct >= 75.0:
            return "Distinction (First Division)"
        elif pct >= 60.0:
            return "First Division"
        elif pct >= 45.0:
            return "Second Division"
        elif pct >= 33.0:
            return "Third Division"
        else:
            return "Needs Improvement"

    @property
    def overall_grade(self):
        pct = self.percentage
        if pct >= 90.0:
            return "A+"
        elif pct >= 80.0:
            return "A"
        elif pct >= 70.0:
            return "B+"
        elif pct >= 60.0:
            return "B"
        elif pct >= 50.0:
            return "C"
        elif pct >= 33.0:
            return "D"
        else:
            return "F"


class SubjectScore(db.Model):
    __tablename__ = 'subject_scores'

    id = db.Column(db.Integer, primary_key=True)
    report_card_id = db.Column(db.Integer, db.ForeignKey('report_cards.id', ondelete='CASCADE'), nullable=False)
    subject_name = db.Column(db.String(150), nullable=False)
    max_marks = db.Column(db.Float, default=100.0, nullable=False)
    obtained_marks = db.Column(db.Float, nullable=False)
    grade = db.Column(db.String(10), nullable=True)

    def calculate_grade(self):
        if self.max_marks <= 0:
            return "N/A"
        pct = (self.obtained_marks / self.max_marks) * 100
        if pct >= 90:
            return "A+"
        elif pct >= 80:
            return "A"
        elif pct >= 70:
            return "B+"
        elif pct >= 60:
            return "B"
        elif pct >= 50:
            return "C"
        elif pct >= 33:
            return "D"
        else:
            return "F"
