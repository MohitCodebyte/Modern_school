from flask import Blueprint, render_template

admissions_bp = Blueprint('admissions', __name__, url_prefix='/admissions')

@admissions_bp.route('/how-to-apply')
def how_to_apply():
    return render_template('admissions/how_to_apply.html')

@admissions_bp.route('/timeline')
def timeline():
    return render_template('admissions/timeline.html')

@admissions_bp.route('/tuition-financial-aid')
def tuition_financial_aid():
    return render_template('admissions/tuition_financial_aid.html')

@admissions_bp.route('/schedule-tour')
def schedule_tour():
    return render_template('admissions/schedule_tour.html')

@admissions_bp.route('/open-house')
def open_house():
    return render_template('admissions/open_house.html')

@admissions_bp.route('/virtual-info-sessions')
def virtual_info_sessions():
    return render_template('admissions/virtual_info_sessions.html')

@admissions_bp.route('/faqs')
def faqs():
    return render_template('admissions/faqs.html')

@admissions_bp.route('/scholarships')
def scholarships():
    return render_template('admissions/scholarships.html')
