from fastapi import FastAPI
from src.config.settings import settings
from fastapi import Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.sessions import get_db
from src.utils.api_error import ApiError, api_error_handler
from src.routes.auth_route import router as auth_router


app = FastAPI(title=settings.PROJECT_NAME, debug=settings.DEBUG)
app.add_exception_handler(ApiError,api_error_handler)

@app.get("/")
async def root():
    return {"message": "Authentication API is running"}

@app.get("/health/database")
async def database_health(db: AsyncSession = Depends(get_db)):
    try:
        await db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "PostgreSQL connected successfully"
        }
    except Exception:
         raise ApiError(message="Database connection failed", status_code=500, error_code="DB_CONNECTION_ERROR")


# Include the authentication router
app.include_router(auth_router)