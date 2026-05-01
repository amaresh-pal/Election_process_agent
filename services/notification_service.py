import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def send_email(to_email, subject, body):
    """Send an email notification."""
    smtp_host = os.environ.get('SMTP_HOST', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', 587))
    smtp_user = os.environ.get('SMTP_USER', '')
    smtp_pass = os.environ.get('SMTP_PASS', '')

    if not smtp_user:
        print(f"[MOCK EMAIL] To: {to_email} | Subject: {subject}")
        return True

    msg = MIMEMultipart()
    msg['From'] = smtp_user
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'html'))

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False

def send_voting_reminder(voter):
    """Send a voting day reminder to a voter."""
    subject = "Election Reminder - Your vote matters!"
    body = f"""
    <h2>Dear {voter['name']},</h2>
    <p>This is a reminder that today is <strong>Election Day</strong>!</p>
    <p>Your polling booth: <strong>{voter.get('polling_booth_id', 'Check your voter slip')}</strong></p>
    <p>Polling hours: <strong>7:00 AM - 6:00 PM</strong></p>
    <p>Please carry a valid photo ID.</p>
    <p>Every vote counts. Make your voice heard!</p>
    """
    return send_email(voter['email'], subject, body)
