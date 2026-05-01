# Election Assistant - Architecture

## Overview

A Flask-based web application to assist voters with registration verification, polling booth finding, queue monitoring, and election FAQs via an AI chatbot.

## Tech Stack

- **Backend**: Python 3.11 + Flask 3.0
- **Frontend**: Jinja2 Templates, Vanilla JS, CSS3
- **Data**: JSON files (upgradeable to SQLite/PostgreSQL)
- **AI**: Anthropic Claude API (fallback to rule-based FAQ)
- **Optional**: Firebase (cloud storage), Google Maps (directions)

## Architecture Diagram

```
Browser
  │
  ├── GET/POST → Flask Routes (routes/)
  │                  │
  │                  ├── home.py      → index.html
  │                  ├── voter.py     → voter_dashboard, verify, eligibility
  │                  ├── admin.py     → admin_dashboard (protected)
  │                  ├── chatbot.py   → chat UI + API endpoint
  │                  └── transparency.py → queue, results, live stats
  │
  └── Models (models/)
       ├── eligibility_checker.py  → age + registration check
       ├── voter_validator.py      → EPIC lookup
       ├── queue_predictor.py      → crowd estimation
       └── fraud_detector.py      → duplicate vote detection
```

## Data Flow

1. User enters EPIC → `voter_validator.py` looks up `voters.json`
2. `eligibility_checker.py` validates age + registration
3. `queue_predictor.py` reads `polling_booths.json` for wait times
4. Chatbot hits Claude API (or fallback FAQ from `faq_data.json`)

## Security Notes

- Admin routes protected by session auth
- Fraud detector tracks failed attempts per EPIC
- In production: use hashed passwords, JWT tokens, database
