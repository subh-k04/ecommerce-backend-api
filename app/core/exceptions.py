from typing import Any, Optional
from fastapi import Request
from fastapi.responses import JSONResponse


class AppException(Exception):
    """Base application exception."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Any] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)


class NotFoundException(AppException):
    """Raised when a requested resource is not found."""

    def __init__(self, message: str = "Resource not found", details: Optional[Any] = None):
        super().__init__(message=message, status_code=404, details=details)


class BadRequestException(AppException):
    """Raised when a request is invalid or malformed."""

    def __init__(self, message: str = "Bad request", details: Optional[Any] = None):
        super().__init__(message=message, status_code=400, details=details)


class UnauthorizedException(AppException):
    """Raised when authentication is required and has failed or not been provided."""

    def __init__(self, message: str = "Unauthorized", details: Optional[Any] = None):
        super().__init__(message=message, status_code=401, details=details)


class ForbiddenException(AppException):
    """Raised when a user is authenticated but lacks required permissions."""

    def __init__(self, message: str = "Forbidden", details: Optional[Any] = None):
        super().__init__(message=message, status_code=403, details=details)


class ConflictException(AppException):
    """Raised when an operation conflicts with the current resource state."""

    def __init__(self, message: str = "Resource conflict", details: Optional[Any] = None):
        super().__init__(message=message, status_code=409, details=details)


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    content = {
        "status": "error",
        "message": exc.message,
    }
    if exc.details is not None:
        content["details"] = exc.details
    return JSONResponse(
        status_code=exc.status_code,
        content=content,
    )
