# Election Assistant - API Documentation

## Voter Endpoints

### POST /voter/api/check
Check voter registration and eligibility.

**Request Body:**
```json
{ "epic": "ABC1234567" }
```

**Response:**
```json
{
  "status": "success",
  "voter": { "name": "Rahul Kumar", "constituency": "Ward 12" },
  "eligibility": { "eligible": true, "age": 35, "reasons": [] }
}
```

---

### GET /voter/api/search?name=Rahul
Search for voters by name.

**Response:**
```json
{
  "status": "success",
  "results": [{ "name": "Rahul Kumar", "constituency": "Ward 12", "epic_partial": "ABC****" }]
}
```

---

## Chatbot Endpoints

### POST /chatbot/api/message
Send a message to the AI assistant.

**Request Body:**
```json
{ "message": "What documents do I need to vote?" }
```

**Response:**
```json
{ "response": "You need your EPIC (Voter ID Card) or Aadhaar / Passport..." }
```

---

## Transparency Endpoints

### GET /transparency/api/live-stats
Get live voter turnout and queue statistics.

**Response:**
```json
{
  "turnout": { "total": 3, "voted": 1, "percentage": 33.3 },
  "queues": [{ "booth_id": "PB001", "current_queue": 45, "estimated_wait_minutes": 20 }]
}
```

---

## Admin Endpoints

### GET /admin/api/stats
Get admin-level statistics (requires session auth).

**Response:**
```json
{ "total_voters": 3, "voted": 1, "pending": 2, "turnout_pct": 33.33 }
```
