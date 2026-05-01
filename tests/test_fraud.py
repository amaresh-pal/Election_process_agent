import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.fraud_detector import check_duplicate_vote, record_failed_attempt, is_blocked

def test_no_duplicate_unvoted():
    # V001 and V002 have not voted
    is_dup, msg = check_duplicate_vote("ABC1234567")
    assert is_dup == False

def test_duplicate_voted():
    # V003 has already voted
    is_dup, msg = check_duplicate_vote("DEF4567890")
    assert is_dup == True

def test_blocking_after_max_attempts():
    epic = "TST0000001"
    for _ in range(3):
        record_failed_attempt(epic)
    assert is_blocked(epic) == True

if __name__ == '__main__':
    test_no_duplicate_unvoted()
    test_duplicate_voted()
    test_blocking_after_max_attempts()
    print("All fraud tests passed!")
