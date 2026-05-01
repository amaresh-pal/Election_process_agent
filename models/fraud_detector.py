from utils.file_handler import read_voters
from utils.constants import MAX_FAILED_ATTEMPTS

# Simple in-memory failed attempt tracker (use Redis/DB in production)
_failed_attempts = {}

def check_duplicate_vote(epic):
    """Check if a voter has already voted."""
    voters = read_voters()
    for voter in voters:
        if voter['epic'] == epic.upper():
            if voter.get('has_voted', False):
                return True, "This EPIC has already been used to vote."
            return False, "OK"
    return False, "Voter not found"

def record_failed_attempt(epic):
    """Record a failed verification attempt."""
    _failed_attempts[epic] = _failed_attempts.get(epic, 0) + 1
    return _failed_attempts[epic]

def is_blocked(epic):
    """Check if an EPIC is temporarily blocked due to too many failed attempts."""
    attempts = _failed_attempts.get(epic, 0)
    return attempts >= MAX_FAILED_ATTEMPTS

def detect_suspicious_activity(epic, ip_address=None):
    """Run basic fraud detection checks."""
    flags = []
    
    if is_blocked(epic):
        flags.append("Too many failed verification attempts")
    
    duplicate, msg = check_duplicate_vote(epic)
    if duplicate:
        flags.append(msg)
    
    return {
        "suspicious": len(flags) > 0,
        "flags": flags,
        "failed_attempts": _failed_attempts.get(epic, 0)
    }
