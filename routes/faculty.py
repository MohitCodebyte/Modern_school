from flask import Blueprint, render_template
from models import Faculty

faculty_bp = Blueprint('faculty', __name__, url_prefix='/faculty')

@faculty_bp.route('/meet-the-faculty')
def meet_the_faculty():
    faculty_list = Faculty.query.order_by(Faculty.display_order.asc(), Faculty.name.asc()).all()
    return render_template('faculty/meet_the_faculty.html', faculty_list=faculty_list)

@faculty_bp.route('/department-heads')
def department_heads():
    department_heads = Faculty.query.order_by(Faculty.display_order.asc()).all()
    return render_template('faculty/department_heads.html', faculty_list=department_heads)

@faculty_bp.route('/teaching-philosophy')
def teaching_philosophy():
    return render_template('faculty/teaching_philosophy.html')

@faculty_bp.route('/careers/job-openings')
def job_openings():
    return render_template('faculty/job_openings.html')

@faculty_bp.route('/careers/why-teach-here')
def why_teach_here():
    return render_template('faculty/why_teach_here.html')
