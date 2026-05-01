import re

def validate_epic(epic):
    """Validate EPIC (Voter ID) format: 3 letters + 7 digits."""
    pattern = r'^[A-Z]{3}[0-9]{7}$'
    return bool(re.match(pattern, epic.upper()))

def validate_phone(phone):
    """Validate Indian phone number (10 digits)."""
    pattern = r'^[6-9][0-9]{9}$'
    return bool(re.match(pattern, phone))

def validate_email(email):
    """Basic email validation."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_dob(dob_str):
    """Validate date of birth format YYYY-MM-DD."""
    from datetime import datetime
    try:
        datetime.strptime(dob_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False
