from fastapi import APIRouter
from src.controllers.auth import (register_user, login_user)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

router.post ("/register")(register_user)
router.post("/login")(login_user)