from utils.file_handler import read_booths
from utils.constants import QUEUE_LOW, QUEUE_MEDIUM, QUEUE_HIGH
from datetime import datetime

def get_queue_status(booth_id):
    """Get current queue status for a polling booth."""
    booths = read_booths()
    booth = next((b for b in booths if b['id'] == booth_id), None)
    if not booth:
        return None
    
    queue = booth['current_queue']
    wait = booth['estimated_wait_minutes']
    
    if queue <= QUEUE_LOW:
        level = "low"
        color = "green"
    elif queue <= QUEUE_MEDIUM:
        level = "medium"
        color = "orange"
    else:
        level = "high"
        color = "red"
    
    return {
        "booth_id": booth_id,
        "booth_name": booth['name'],
        "current_queue": queue,
        "estimated_wait_minutes": wait,
        "queue_level": level,
        "color": color,
        "best_time": _suggest_best_time(queue)
    }

def get_all_queue_statuses():
    """Get queue status for all booths."""
    booths = read_booths()
    return [get_queue_status(b['id']) for b in booths]

def _suggest_best_time(current_queue):
    hour = datetime.now().hour
    if current_queue > QUEUE_MEDIUM:
        if hour < 10:
            return "Queue is busy. Try after 11 AM."
        elif hour < 14:
            return "Queue is busy. Try after 2 PM or early morning."
        else:
            return "Queue is busy. Try early morning tomorrow."
    return "Good time to visit now!"
