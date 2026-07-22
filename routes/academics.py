from flask import Blueprint, render_template

academics_bp = Blueprint('academics', __name__, url_prefix='/academics')

@academics_bp.route('/stem-robotics')
def stem_robotics():
    return render_template('academics/stem_robotics.html')

@academics_bp.route('/humanities-ethics')
def humanities_ethics():
    return render_template('academics/humanities_ethics.html')

@academics_bp.route('/fine-arts')
def fine_arts():
    return render_template('academics/fine_arts.html')

@academics_bp.route('/venture-incubator')
def venture_incubator():
    return render_template('academics/venture_incubator.html')

@academics_bp.route('/grade-levels')
def grade_levels():
    return render_template('academics/grade_levels.html')

@academics_bp.route('/course-catalog')
def course_catalog():
    return render_template('academics/course_catalog.html')

@academics_bp.route('/learning-philosophy')
def learning_philosophy():
    return render_template('academics/learning_philosophy.html')

@academics_bp.route('/library')
def library():
    return render_template('academics/library.html')

@academics_bp.route('/research-labs')
def research_labs():
    return render_template('academics/research_labs.html')

@academics_bp.route('/study-abroad')
def study_abroad():
    return render_template('academics/study_abroad.html')
