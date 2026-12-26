from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


from src.schemas.user_schemas import UserCreate, UserLogin, UserResponse
from src.config.sessions import get_db
from src.models.user_models import User
from src.utils.security import hash_password, verify_password
from src.utils.api_error import ApiError
from src.utils.api_response import ApiResponse

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
    responses={404: {"description": "Not found"}},
)

# Register a new user endpoint POST /auth/register
@router.post("/register") 
async def register_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    # Check if the user already exists
    result = await db.execute(select(User).where(User.email == user_data.email))
    if result.scalar_one_or_none():
        raise ApiError(status_code=400, message="Email already registered")

    # Hash the password
    hashed_password = hash_password(user_data.password)

    # Create a new user instance
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        is_active=True,
        is_verified=False,
    )

    # Add the new user to the database
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    # Convert SQLAlchemy object into Pydantic schema
    user_response = UserResponse.model_validate(new_user)

    return ApiResponse.success(
        message="User registered successfully",
        data={
            "user": user_response.model_dump(mode="json"),
        }
    )


@router.post("/login")
async def login_user(user_data: UserLogin, db: AsyncSession = Depends(get_db)):
    # Find the user by email
    result = await db.execute(select(User).where(User.email == user_data.email))
    user = result.scalar_one_or_none()
    if not user:
        raise ApiError(status_code=404, message="User not found")

    # Verify the password
    if not verify_password(user_data.password, user.hashed_password):
        raise ApiError(status_code=400, message="Invalid credentials")
    
    # Convert SQLAlchemy object into Pydantic schema
    user_response = UserResponse.model_validate(user)
    return ApiResponse.success(
        message="Login successful",
        data={
            "user": user_response.model_dump(mode="json"),

        }
    )