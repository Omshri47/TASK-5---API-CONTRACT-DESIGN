# 🎯 Interview System API Contract

RESTful FastAPI implementation for technical interview platform.

## 🚀 Quick Start

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

**Swagger UI**: http://127.0.0.1:8000/docs  
**ReDoc**: http://127.0.0.1:8000/redoc

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/interview/start` | **201** Start interview, get first question |
| `POST` | `/interview/answer` | **200** Submit answer for current question |
| `POST` | `/interview/next` | **200** Get decision + next question |
| `POST` | `/interview/end` | **200** End interview session |

## 📄 Request/Response Schemas

### 1. Start Interview
```bash
curl -X POST "http://127.0.0.1:8000/interview/start" \
  -H "Content-Type: application/json" \
  -d '{"candidate_id": "candidate_123"}'
```

**Response** (201):
```json
{
  "success": true,
  "message": "Interview started successfully",
  "session_id": "550e8400-e29b-41d4-a716-446655440001",
  "first_question": {
    "id": "q1",
    "text": "Explain HTTP/1.1 vs HTTP/2",
    "type": "open_ended",
    "expected_time_minutes": 5
  }
}
```

### 2. Submit Answer
```bash
curl -X POST "http://127.0.0.1:8000/interview/answer" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "550e8400-e29b-41d4-a716-446655440001",
    "answer": {
      "question_id": "q1",
      "answer_text": "HTTP/1.1 uses text headers...",
      "time_spent_seconds": 180
    }
  }'
```

### 3. Get Next Question
```bash
curl -X POST "http://127.0.0.1:8000/interview/next" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "550e8400-e29b-41d4-a716-446655440001",
    "answer": {"question_id": "q1", "answer_text": "sample"}
  }'
```

**Response**:
```json
{
  "success": true,
  "decision": {
    "decision": "PROCEED",
    "feedback": "Good answer on q1",
    "score": 8.5
  },
  "question": {...next_question},
  "interview_completed": false
}
```

### 4. End Interview
```bash
curl -X POST "http://127.0.0.1:8000/interview/end" \
  -H "Content-Type: application/json" \
  -d '{"session_id": "550e8400-e29b-41d4-a716-446655440001"}'
```

## ⚠️ Error Responses

| Code | Status | Scenario |
|------|--------|----------|
| `SESSION_NOT_FOUND` | `404` | Invalid session_id |
| `DUPLICATE_ANSWER` | `409` | Answer already submitted |
| `SESSION_TIMEOUT` | `408` | 60min timeout |
| `INVALID_SESSION` | `400` | Wrong question order |

**Example**:
```json
{
  "success": false,
  "error": "Session not found",
  "code": "SESSION_NOT_FOUND"
}
```

## 🧪 Testing

1. **Swagger**: http://127.0.0.1:8000/docs (Try it out!)
2. **Postman**: Import `postman_collection.json`
3. **Full Flow**:
   ```
   start → answer → next → answer → next → ... → end
   ```

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────┐    ┌──────────────┐
│   Frontend      │───▶│   FastAPI    │───▶│   Sessions    │
│   (React/Vue)   │    │   Endpoints  │    │   (Redis/DB)  │
└─────────────────┘    └──────────────┘    └──────────────┘
```

## ✅ Acceptance Criteria ✓

- [x] **4 Core APIs** with proper schemas and status codes
- [x] **Swagger/OpenAPI** documentation auto-generated
- [x] **Postman collection** with examples
- [x] **Edge cases** handled (404, 409, 408, 400, 422)
- [x] **RESTful** naming and JSON-only
- [x] **Testable** endpoints with realistic payloads

---
*Ready for production integration with real question database and answer evaluation.*
