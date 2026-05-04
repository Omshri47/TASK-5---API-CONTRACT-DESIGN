from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Base models
class APIResponse(BaseModel):
    success: bool = True
    message: str = "Success"

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    code: str

# Interview System Models
class Question(BaseModel):
    id: str = Field(..., description="Unique question identifier")
    text: str = Field(..., description="Question content")
    type: str = Field(default="multiple_choice", description="Question type")
    options: Optional[list[str]] = Field(default=None, description="Answer options for MCQ")
    expected_time_minutes: int = Field(..., ge=1, le=60, description="Expected time")

class Answer(BaseModel):
    question_id: str = Field(..., description="Question this answer belongs to")
    answer_text: str = Field(..., description="Candidate's answer")
    time_spent_seconds: int = Field(..., ge=0, description="Time spent on this answer")
    confidence_score: Optional[float] = Field(None, ge=0.0, le=1.0, description="Candidate confidence (0-1)")

class Decision(BaseModel):
    decision: str = Field(..., description="PROCEED, REJECT, or REVIEW")
    feedback: str = Field(..., description="Feedback on previous answer")
    score: Optional[float] = Field(None, ge=0.0, le=10.0, description="Score out of 10")

class StartRequest(BaseModel):
    candidate_id: str = Field(..., description="Unique candidate identifier")

class StartResponse(APIResponse):
    session_id: str
    first_question: Question
    max_questions: int = 5
    time_limit_minutes: int = 60

class AnswerRequest(BaseModel):
    session_id: str = Field(..., description="Unique session identifier")
    answer: Answer

class NextResponse(APIResponse):
    decision: Decision
    question: Optional['Question'] = None
    interview_completed: bool = False

class EndRequest(BaseModel):
    session_id: str = Field(..., description="Session to terminate")

# Session storage (for demo)
class InterviewSession(BaseModel):
    session_id: str
    candidate_id: str
    questions: list['Question']
    answers: list['Answer']
    current_question_index: int = 0
    started_at: datetime
    status: str = "active"  # active, completed, timeout

