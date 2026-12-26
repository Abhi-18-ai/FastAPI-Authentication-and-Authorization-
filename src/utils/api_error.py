from fastapi import Request
from fastapi.responses import JSONResponse


class ApiError(Exception):
    def __init__(
        self, message: str, status_code: int = 400, error_code: str = "API_ERROR"
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)

#Exception is converted into JSON response
async def api_error_handler(request: Request, exc: Exception):
    assert isinstance(exc, ApiError) # check that the received exception is instance of ApiError
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {"code": exc.error_code, "message": exc.message},
        },
    )
