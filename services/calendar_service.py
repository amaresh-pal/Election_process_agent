from datetime import datetime

def create_ical_event(title, date_str, description, location=""):
    """Generate an iCal (.ics) event string for election reminders."""
    dt = datetime.strptime(date_str, '%Y-%m-%d')
    dt_str = dt.strftime('%Y%m%d')
    now_str = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    
    ical = f"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Election Assistant//EN
BEGIN:VEVENT
DTSTART;VALUE=DATE:{dt_str}
DTEND;VALUE=DATE:{dt_str}
SUMMARY:{title}
DESCRIPTION:{description}
LOCATION:{location}
DTSTAMP:{now_str}
END:VEVENT
END:VCALENDAR"""
    return ical

def get_election_reminders(schedule):
    """Get all election dates as calendar events."""
    events = []
    for phase in schedule.get('phases', []):
        events.append({
            "title": f"Election Day - Phase {phase['phase']}",
            "date": phase['date'],
            "description": f"Voting for {', '.join(phase['constituencies'])}. Hours: {phase['voting_hours']['start']} - {phase['voting_hours']['end']}",
            "ical": create_ical_event(
                f"Election Day - Phase {phase['phase']}",
                phase['date'],
                "Go vote! Bring your Voter ID.",
                "Your local polling booth"
            )
        })
    return events
