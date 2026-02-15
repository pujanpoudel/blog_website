"""Custom exceptions for the application."""


class BlogPlatformException(Exception):
    """Base exception for all application errors."""
    
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NotFoundException(BlogPlatformException):
    """Resource not found exception."""
    
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, status_code=404)


class UnauthorizedException(BlogPlatformException):
    """Unauthorized access exception."""
    
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, status_code=401)


class ForbiddenException(BlogPlatformException):
    """Forbidden access exception."""
    
    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, status_code=403)


class ValidationException(BlogPlatformException):
    """Validation error exception."""
    
    def __init__(self, message: str = "Validation error"):
        super().__init__(message, status_code=422)


class DuplicateException(BlogPlatformException):
    """Duplicate resource exception."""
    
    def __init__(self, message: str = "Resource already exists"):
        super().__init__(message, status_code=409)
