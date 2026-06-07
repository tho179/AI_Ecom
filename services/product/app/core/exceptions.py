"""
Custom application exceptions.

Provides a hierarchy of HTTP-aware exceptions used across the
service layer and surfaced by FastAPI exception handlers.
"""


class AppException(Exception):
    """Base application exception.

    All custom exceptions inherit from this class so that a single
    FastAPI exception handler can catch every domain error.
    """

    def __init__(
        self,
        status_code: int = 500,
        detail: str = "An unexpected error occurred",
        error_code: str = "INTERNAL_ERROR",
    ) -> None:
        self.status_code = status_code
        self.detail = detail
        self.error_code = error_code
        super().__init__(self.detail)


class NotFoundException(AppException):
    """Raised when a requested resource does not exist (HTTP 404)."""

    def __init__(
        self,
        detail: str = "Resource not found",
        error_code: str = "NOT_FOUND",
    ) -> None:
        super().__init__(status_code=404, detail=detail, error_code=error_code)


class ConflictException(AppException):
    """Raised on unique-constraint violations or state conflicts (HTTP 409)."""

    def __init__(
        self,
        detail: str = "Resource already exists",
        error_code: str = "CONFLICT",
    ) -> None:
        super().__init__(status_code=409, detail=detail, error_code=error_code)


class ValidationException(AppException):
    """Raised when business-rule validation fails (HTTP 422)."""

    def __init__(
        self,
        detail: str = "Validation error",
        error_code: str = "VALIDATION_ERROR",
    ) -> None:
        super().__init__(status_code=422, detail=detail, error_code=error_code)


class InternalException(AppException):
    """Raised for unexpected internal errors (HTTP 500)."""

    def __init__(
        self,
        detail: str = "Internal server error",
        error_code: str = "INTERNAL_ERROR",
    ) -> None:
        super().__init__(status_code=500, detail=detail, error_code=error_code)
