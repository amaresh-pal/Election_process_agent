import json
import os

BASE_DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def read_voters():
    with open(os.path.join(BASE_DATA_DIR, 'voters.json')) as f:
        return json.load(f)

def write_voters(voters):
    with open(os.path.join(BASE_DATA_DIR, 'voters.json'), 'w') as f:
        json.dump(voters, f, indent=2)

def read_booths():
    with open(os.path.join(BASE_DATA_DIR, 'polling_booths.json')) as f:
        return json.load(f)

def read_schedule():
    with open(os.path.join(BASE_DATA_DIR, 'election_schedule.json')) as f:
        return json.load(f)

def read_faqs():
    with open(os.path.join(BASE_DATA_DIR, 'faq_data.json')) as f:
        return json.load(f)
