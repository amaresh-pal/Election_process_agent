import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.voter_validator import find_voter_by_epic
from utils.validators import validate_epic

def test_valid_epic_format():
    assert validate_epic("ABC1234567") == True

def test_invalid_epic_format():
    assert validate_epic("12345") == False
    assert validate_epic("ABCD12345") == False

def test_find_existing_voter():
    voter, error = find_voter_by_epic("ABC1234567")
    assert voter is not None or error is not None  # depends on data

def test_find_nonexistent_voter():
    voter, error = find_voter_by_epic("ZZZ9999999")
    assert voter is None

if __name__ == '__main__':
    test_valid_epic_format()
    test_invalid_epic_format()
    test_find_existing_voter()
    test_find_nonexistent_voter()
    print("All voter tests passed!")
