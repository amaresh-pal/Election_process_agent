from utils.file_handler import read_voters
from utils.validators import validate_epic

def find_voter_by_epic(epic):
    """Find a voter by their EPIC number."""
    if not validate_epic(epic):
        return None, "Invalid EPIC format"
    
    voters = read_voters()
    epic_upper = epic.upper()
    for voter in voters:
        if voter['epic'] == epic_upper:
            return voter, None
    return None, "Voter not found"

def find_voter_by_name(name):
    """Find voters by name (partial match)."""
    voters = read_voters()
    name_lower = name.lower()
    matches = [v for v in voters if name_lower in v['name'].lower()]
    return matches

def mark_voted(epic):
    """Mark a voter as having voted."""
    from utils.file_handler import write_voters
    voters = read_voters()
    for voter in voters:
        if voter['epic'] == epic.upper():
            voter['has_voted'] = True
            write_voters(voters)
            return True, "Vote recorded successfully"
    return False, "Voter not found"
