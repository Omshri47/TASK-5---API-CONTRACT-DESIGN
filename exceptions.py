from fastapi import HTTPException, status
from schemas import ErrorResponse
from typing import Dict, Any

# Custom HTTP Exceptions for Interview System
class SessionNotFoundError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "success": False,
                "error": "Session not found",
                "code": "SESSION_NOT_FOUND"
            }
        )

class DuplicateAnswerError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "success": False,
                "error": "Answer already submitted for this question",
                "code": "DUPLICATE_ANSWER"
            }
        )

class SessionTimeoutError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_408_REQUEST_TIMEOUT,
            detail={
                "success": False,
                "error": "Session has timed out",
                "code": "SESSION_TIMEOUT"
            }
        )

class InvalidSessionError(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "success": False,
                "error": "Invalid session state",
                "code": "INVALID_SESSION"
            }
        )
