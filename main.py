from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from schemas import (
    StartRequest, StartResponse, AnswerRequest, NextResponse, EndRequest,
    Question, Answer, Decision, APIResponse, ErrorResponse, InterviewSession
)
from exceptions import (
    SessionNotFoundError, DuplicateAnswerError, 
    SessionTimeoutError, InvalidSessionError
)
from typing import Dict, Optional
from datetime import datetime, timedelta
import uuid
import time

app = FastAPI(
    title="Interview System API",
    description="RESTful API for conducting technical interviews",
    version="1.0.0"
)

# In-memory storage (for demo - use Redis/DB in production)
sessions: Dict[str, InterviewSession] = {}

def get_session(session_id: str) -> Optional[InterviewSession]:
    """Get session and check if active/valid"""
    if session_id not in sessions:
        raise SessionNotFoundError()
    
    session = sessions[session_id]
    if session.status != "active":
        raise InvalidSessionError()
    
    # Check timeout (60 minutes)
    if datetime.now() - session.started_at > timedelta(minutes=60):
        session.status = "timeout"
        raise SessionTimeoutError()
    
    return session

# Sample questions for demo
SAMPLE_QUESTIONS = [
    Question(
        id="q1",
        text="Explain the difference between HTTP/1.1 and HTTP/2",
        type="open_ended",
        expected_time_minutes=5
    ),
    Question(
        id="q2",
        text="Write a Python function to reverse a linked list",
        type="coding",
        expected_time_minutes=10
    ),
    Question(
        id="q3",
        text="What is database normalization? Explain 1NF, 2NF, 3NF.",
        type="multiple_choice",
        options=[
            "1NF: Atomic values, 2NF: No partial dependency, 3NF: No transitive dependency",
            "1NF: Duplicate rows, 2NF: Composite keys, 3NF: Full normalization",
            "1NF: Primary key, 2NF: Foreign key, 3NF: Unique constraint"
        ],
        expected_time_minutes=7
    )
]

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(error=exc.detail["error"], code=exc.detail["code"])
    )

@app.post("/interview/start", response_model=StartResponse, status_code=status.HTTP_201_CREATED)
async def start_interview(request: StartRequest):
    """Start a new interview session"""
    session_id = str(uuid.uuid4())
    
    # Copy first 5 questions for this session
    questions = SAMPLE_QUESTIONS[:5]
    
    session = InterviewSession(
        session_id=session_id,
        candidate_id=request.candidate_id,
        questions=questions,
        answers=[],
        current_question_index=0,
        started_at=datetime.now()
    )
    
    sessions[session_id] = session
    
    return StartResponse(
        session_id=session_id,
        first_question=questions[0],
        max_questions=len(questions),
        message="Interview started successfully"
    )

@app.post("/interview/answer", response_model=APIResponse, status_code=status.HTTP_200_OK)
async def submit_answer(request: AnswerRequest):
    """Submit answer for current question"""
    session = get_session(request.session_id)
    
    current_idx = session.current_question_index
    if current_idx >= len(session.questions):
        raise InvalidSessionError()
    
    # Check for duplicate answer
    for existing_answer in session.answers:
        if existing_answer.question_id == request.answer.question_id:
            raise DuplicateAnswerError()
    
    # Validate question ID matches current question
    if session.questions[current_idx].id != request.answer.question_id:
        raise InvalidSessionError()
    
    # Store answer
    session.answers.append(request.answer)
    session.current_question_index += 1
    
    return APIResponse(message="Answer submitted successfully")

@app.post("/interview/next", response_model=NextResponse, status_code=status.HTTP_200_OK)
async def get_next_question(request: AnswerRequest):
    """Get decision on previous answer + next question"""
    session = get_session(request.session_id)
    
    # Simulate decision (replace with actual evaluation logic)
    prev_idx = len(session.answers) - 1
    if prev_idx < 0:
        raise InvalidSessionError()
    
    decision = Decision(
        decision="PROCEED" if prev_idx < 3 else "REVIEW",
        feedback=f"Good answer on {session.answers[prev_idx].question_id}. Moving to next.",
        score=round(time.time() % 10, 1)  # Demo score
    )
    
    if session.current_question_index >= len(session.questions):
        return NextResponse(
            decision=decision,
            interview_completed=True,
            message="Interview completed"
        )
    
    next_question = session.questions[session.current_question_index]
    
    return NextResponse(
        decision=decision,
        question=next_question,
        message="Next question ready"
    )

@app.post("/interview/end", response_model=APIResponse, status_code=status.HTTP_200_OK)
async def end_interview(request: EndRequest):
    """End interview session"""
    session = get_session(request.session_id)
    session.status = "completed"
    
    del sessions[request.session_id]
    return APIResponse(message="Interview session ended successfully")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
