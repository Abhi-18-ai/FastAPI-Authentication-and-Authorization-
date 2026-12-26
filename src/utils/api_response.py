from typing import Any
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

class ApiResponse:
    @staticmethod
    def success(
        message: str = "Request successful",
        data: Any = None,
        status_code: int = 200,
    ):
        return JSONResponse(
            status_code=status_code,
            content=jsonable_encoder({
                "success": True,
                "message": message,
                "data": data
            })
        )