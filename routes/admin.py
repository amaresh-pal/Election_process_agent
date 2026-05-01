from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from utils.file_handler import read_voters, read_booths
from models.queue_predictor import get_all_queue_statuses

admin_bp = Blueprint('admin', __name__)

ADMIN_CREDENTIALS = {"admin": "election2025"}  # Replace with proper auth in production

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if ADMIN_CREDENTIALS.get(username) == password:
            session['admin'] = True
            return redirect(url_for('admin.dashboard'))
        return render_template('admin_dashboard.html', error="Invalid credentials")
    return render_template('admin_dashboard.html')

@admin_bp.route('/dashboard')
def dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin.login'))
    voters = read_voters()
    total = len(voters)
    voted = sum(1 for v in voters if v.get('has_voted'))
    queues = get_all_queue_statuses()
    return render_template('admin_dashboard.html', total=total, voted=voted, queues=queues, voters=voters)

@admin_bp.route('/api/stats')
def api_stats():
    voters = read_voters()
    total = len(voters)
    voted = sum(1 for v in voters if v.get('has_voted'))
    return jsonify({"total_voters": total, "voted": voted, "pending": total - voted, "turnout_pct": round(voted/total*100, 2) if total else 0})
