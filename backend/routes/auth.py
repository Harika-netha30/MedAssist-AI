
from fastapi import APIRouter, Header
from pydantic import BaseModel

from users import (
    create_users_table,
    register_user,
    login_user,
    create_session,
    delete_session,
)

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)

class AuthRequest(BaseModel):
    username: str
    password: str


create_users_table()


@router.post("/register")
def register(request: AuthRequest):

    username = request.username.strip()

    if not username:
        return {"success": False, "message": "Username is required."}

    if not request.password.strip():
        return {"success": False, "message": "Password is required."}

    if len(request.password) < 6:
        return {"success": False, "message": "Password must contain at least 6 characters."}

    try:
        result = register_user(username, request.password)

        if not result:
            return {"success": False, "message": "Username already exists."}

        return {
            "success": True,
            "message": "Registration successful.",
            "username": username
        }

    except Exception:
        return {"success": False, "message": "Registration failed."}


@router.post("/login")
def login(request: AuthRequest):

    username = request.username.strip()

    if not username:
        return {"success": False, "message": "Username is required."}

    if not request.password.strip():
        return {"success": False, "message": "Password is required."}

    try:
        user = login_user(username, request.password)

        if not user:
            return {
                "success": False,
                "message": "Invalid username or password."
            }

        token = create_session(username)

        return {
            "success": True,
            "message": "Login successful.",
            "token": token,
            "user": {
                "id": user[0],
                "username": user[1],
                "login_count": user[3] + 1
            }
        }

    except Exception:
        return {"success": False, "message": "Login failed."}


@router.post("/logout")
def logout(authorization: str = Header(default=None)):

    if not authorization or not authorization.startswith("Bearer "):
        return {"success": False, "message": "Invalid session."}

    token = authorization.split(" ", 1)[1]
    delete_session(token)

    return {
        "success": True,
        "message": "Logged out successfully."
    }
