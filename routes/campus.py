from flask import Blueprint, render_template

campus_bp = Blueprint('campus', __name__, url_prefix='/campus')

@campus_bp.route('/overview')
def overview():
    return render_template('campus/overview.html')

@campus_bp.route('/classrooms')
def classrooms():
    return render_template('campus/classrooms.html')

@campus_bp.route('/map')
def map_page():
    return render_template('campus/map.html')

@campus_bp.route('/dining')
def dining():
    return render_template('campus/dining.html')

@campus_bp.route('/sports')
def sports():
    return render_template('campus/sports.html')

@campus_bp.route('/auditorium')
def auditorium():
    return render_template('campus/auditorium.html')

@campus_bp.route('/virtual-tour')
def virtual_tour():
    return render_template('campus/virtual_tour.html')
