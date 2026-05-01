from utils.helpers import calculate_age
from utils.constants import MIN_VOTING_AGE

def check_eligibility(voter):
    """
    Check if a voter is eligible to vote.
    Returns dict with eligible bool and reason.
    """
    reasons = []

    # Age check
    age = calculate_age(voter.get('dob', ''))
    if age < MIN_VOTING_AGE:
        reasons.append(f"Must be at least {MIN_VOTING_AGE} years old (current age: {age})")

    # Registration check
    if not voter.get('registered', False):
        reasons.append("Not registered to vote")

    # Already voted check
    if voter.get('has_voted', False):
        reasons.append("Already voted in this election")

    eligible = len(reasons) == 0
    return {
        "eligible": eligible,
        "age": age,
        "reasons": reasons,
        "voter_name": voter.get('name', 'Unknown')
    }
