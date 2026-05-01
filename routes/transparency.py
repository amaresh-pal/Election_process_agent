from flask import Blueprint, render_template, jsonify
from utils.file_handler import read_voters, read_booths, read_schedule
from models.queue_predictor import get_all_queue_statuses

transparency_bp = Blueprint('transparency', __name__)

@transparency_bp.route('/')
def index():
    schedule = read_schedule()
    return render_template('transparency.html', schedule=schedule)

@transparency_bp.route('/results')
def results():
    voters = read_voters()
    total = len(voters)
    voted = sum(1 for v in voters if v.get('has_voted'))
    return render_template('results.html', total=total, voted=voted, pending=total-voted)

@transparency_bp.route('/queue')
def queue():
    queues = get_all_queue_statuses()
    return render_template('queue_status.html', queues=queues)

@transparency_bp.route('/api/live-stats')
def live_stats():
    voters = read_voters()
    total = len(voters)
    voted = sum(1 for v in voters if v.get('has_voted'))
    queues = get_all_queue_statuses()
    return jsonify({
        "turnout": {"total": total, "voted": voted, "percentage": round(voted/total*100, 1) if total else 0},
        "queues": queues
    })
