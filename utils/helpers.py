import json
import os
from datetime import datetime

def load_json(filename):
    """Load a JSON file from the data directory."""
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    with open(data_path, 'r') as f:
        return json.load(f)

def save_json(filename, data):
    """Save data to a JSON file in the data directory."""
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    with open(data_path, 'w') as f:
        json.dump(data, f, indent=2)

def calculate_age(dob_str):
    """Calculate age from date of birth string (YYYY-MM-DD)."""
    dob = datetime.strptime(dob_str, '%Y-%m-%d')
    today = datetime.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age

def format_time(minutes):
    """Format minutes into readable wait time string."""
    if minutes < 60:
        return f"{minutes} minutes"
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours}h {mins}m"

def success_response(data, message="Success"):
    return {"status": "success", "message": message, "data": data}

def error_response(message, code=400):
    return {"status": "error", "message": message, "code": code}
