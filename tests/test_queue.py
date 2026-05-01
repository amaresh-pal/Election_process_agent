import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.queue_predictor import get_queue_status, get_all_queue_statuses

def test_get_queue_status_valid():
    result = get_queue_status("PB001")
    assert result is not None
    assert "queue_level" in result
    assert result["queue_level"] in ["low", "medium", "high"]

def test_get_queue_status_invalid():
    result = get_queue_status("INVALID_ID")
    assert result is None

def test_get_all_queues():
    results = get_all_queue_statuses()
    assert isinstance(results, list)
    assert len(results) > 0

if __name__ == '__main__':
    test_get_queue_status_valid()
    test_get_queue_status_invalid()
    test_get_all_queues()
    print("All queue tests passed!")
