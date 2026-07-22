from flask import Blueprint, render_template

community_bp = Blueprint('community', __name__, url_prefix='/community')

@community_bp.route('/clubs-activities')
def clubs_activities():
    return render_template('community/clubs_activities.html')

@community_bp.route('/athletics')
def athletics():
    return render_template('community/athletics.html')

@community_bp.route('/events-calendar')
def events_calendar():
    return render_template('community/events_calendar.html')

@community_bp.route('/alumni-network')
def alumni_network():
    return render_template('community/alumni_network.html')

@community_bp.route('/success-stories')
def success_stories():
    return render_template('community/success_stories.html')

@community_bp.route('/parent-portal')
def parent_portal():
    return render_template('community/parent_portal.html')

@community_bp.route('/newsletter')
def newsletter():
    return render_template('community/newsletter.html')

@community_bp.route('/volunteer')
def volunteer():
    return render_template('community/volunteer.html')
