from fastapi import Request
from fastapi.responses import JSONResponse

class AppException(Exception):
    def __init__(self, code: str, message: str, fields: dict = None):
        self.code = code
        self.message = message
        self.fields = fields or {}

def format_error_response(code: str, message: str, fields: dict = None):
    return {
        "error": {
            "code": code,
            "message": message,
            "fields": fields or {}
        }
    }

async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=400,
        content=format_error_response(exc.code, exc.message, exc.fields)
    )
