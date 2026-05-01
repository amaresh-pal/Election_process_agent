# 🗳️ Election Assistant

An AI-powered web application to help voters navigate the election process — from checking eligibility to finding their polling booth and monitoring live queue times.

## Features

- ✅ **Voter Eligibility Check** — Verify registration and eligibility by EPIC number
- 📍 **Polling Booth Finder** — Locate your booth with distance and directions
- ⏱️ **Live Queue Status** — Real-time crowd estimates for each booth
- 🤖 **AI Chatbot** — Claude-powered assistant for election FAQs
- 📊 **Transparency Dashboard** — Live voter turnout and election progress
- 🔐 **Admin Panel** — Secure dashboard for election officials

## Quick Start

```bash
# Clone the repo
git clone https://github.com/your-username/election-assistant
cd election-assistant

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables (optional)
cp .env.example .env
# Edit .env with your API keys

# Run
python app.py
```

Open http://localhost:5000

## Environment Variables

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Flask secret key |
| `ANTHROPIC_API_KEY` | For AI chatbot (optional) |
| `GOOGLE_MAPS_API_KEY` | For booth directions (optional) |
| `SMTP_USER` / `SMTP_PASS` | For email notifications (optional) |

## Project Structure

See `docs/architecture.md` for full details.

## Running Tests

```bash
python tests/test_voter.py
python tests/test_queue.py
python tests/test_fraud.py
python tests/test_chatbot.py
```

## Built With

- Flask — Python web framework
- Anthropic Claude API — AI chatbot
- Vanilla JS — Frontend interactions
- JSON — Lightweight data storage

## License

MIT
