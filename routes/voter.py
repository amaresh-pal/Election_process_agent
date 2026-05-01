from flask import Blueprint, render_template, request, jsonify
from models.voter_validator import find_voter_by_epic, find_voter_by_name, mark_voted
from models.eligibility_checker import check_eligibility
from models.queue_predictor import get_queue_status
from models.fraud_detector import detect_suspicious_activity

voter_bp = Blueprint('voter', __name__)

@voter_bp.route('/dashboard')
def dashboard():
    return render_template('voter_dashboard.html')

@voter_bp.route('/verify', methods=['GET', 'POST'])
def verify():
    if request.method == 'POST':
        epic = request.form.get('epic', '').strip()
        voter, error = find_voter_by_epic(epic)
        if error:
            return render_template('verification.html', error=error)
        eligibility = check_eligibility(voter)
        queue = get_queue_status(voter.get('polling_booth_id'))
        return render_template('verification.html', voter=voter, eligibility=eligibility, queue=queue)
    return render_template('verification.html')

@voter_bp.route('/eligibility')
def eligibility():
    return render_template('eligibility.html')

@voter_bp.route('/api/check', methods=['POST'])
def api_check():
    data = request.get_json()
    epic = data.get('epic', '').strip()
    fraud = detect_suspicious_activity(epic, request.remote_addr)
    if fraud['suspicious']:
        return jsonify({"status": "blocked", "flags": fraud['flags']}), 403
    voter, error = find_voter_by_epic(epic)
    if error:
        return jsonify({"status": "error", "message": error}), 404
    eligibility = check_eligibility(voter)
    return jsonify({"status": "success", "voter": voter, "eligibility": eligibility})

@voter_bp.route('/api/search', methods=['GET'])
def api_search():
    name = request.args.get('name', '')
    if len(name) < 3:
        return jsonify({"status": "error", "message": "Name must be at least 3 characters"}), 400
    results = find_voter_by_name(name)
    safe = [{"name": v["name"], "constituency": v["constituency"], "epic_partial": v["epic"][:3] + "****"} for v in results]
    return jsonify({"status": "success", "results": safe})
