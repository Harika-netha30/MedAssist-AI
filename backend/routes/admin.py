import os
import hmac

from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from backend.services.admin_service import (
    get_admin_overview,
    get_admin_users
)

router = APIRouter(
    prefix="/api/admin",
    tags=["Admin Dashboard"]
)

SECRET_KEY = os.getenv("ADMIN_SECRET_KEY")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

serializer = URLSafeTimedSerializer(
    SECRET_KEY or "unconfigured",
    salt="medassist-admin-session"
)


class AdminLoginRequest(BaseModel):
    username: str
    password: str


def verify_admin(authorization):

    if not SECRET_KEY or not ADMIN_USERNAME or not ADMIN_PASSWORD:
        raise HTTPException(
            status_code=503,
            detail="Admin authentication is not configured."
        )

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Admin authentication required."
        )

    token = authorization.split(" ", 1)[1]

    try:
        data = serializer.loads(token, max_age=28800)

        if data.get("role") != "admin":
            raise HTTPException(status_code=403, detail="Access denied.")

        if data.get("username") != ADMIN_USERNAME:
            raise HTTPException(status_code=403, detail="Access denied.")

        return True

    except (BadSignature, SignatureExpired):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired admin session."
        )


@router.post("/login")
def admin_login(request: AdminLoginRequest):

    if not SECRET_KEY or not ADMIN_USERNAME or not ADMIN_PASSWORD:
        raise HTTPException(
            status_code=503,
            detail="Admin authentication is not configured."
        )

    valid_username = hmac.compare_digest(
        request.username.encode(),
        ADMIN_USERNAME.encode()
    )

    valid_password = hmac.compare_digest(
        request.password.encode(),
        ADMIN_PASSWORD.encode()
    )

    if not valid_username or not valid_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid admin credentials."
        )

    token = serializer.dumps({
        "username": ADMIN_USERNAME,
        "role": "admin"
    })

    return {
        "success": True,
        "token": token,
        "username": ADMIN_USERNAME
    }


@router.get("/overview")
def admin_overview(
    authorization: str = Header(default=None)
):

    verify_admin(authorization)

    return {
        "success": True,
        "data": get_admin_overview()
    }

@router.get("/users")
def admin_users(
    authorization: str = Header(default=None)
):
    verify_admin(authorization)

    return {
        "success": True,
        "data": get_admin_users()
    }
