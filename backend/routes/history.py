
from fastapi import APIRouter, Header, HTTPException

from users import (
    get_session_user,
    get_login_history,
)

from database import (
    get_assessments,
    get_activity_history,
)

router = APIRouter(
    prefix="/api/history",
    tags=["Health History"]
)


@router.get("/me")
def get_my_health_history(
    authorization: str = Header(default=None)
):
    # Verify session token
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Please log in to view your health history."
        )

    token = authorization.split(" ", 1)[1]
    username = get_session_user(token)

    if not username:
        raise HTTPException(
            status_code=401,
            detail="Session expired. Please log in again."
        )

    history = []

    # Login history
    login_records = get_login_history(username)

    for record in login_records:
        history.append({
            "id": f"login-{record[0]}",
            "type": "Login",
            "details": "Logged into MedAssist AI",
            "result": "Successful login",
            "date": record[1]
        })

    # Symptom assessment history
    assessments = get_assessments(username)

    for record in assessments:
        history.append({
            "id": f"symptom-{record[0]}",
            "type": "Symptom Analysis",
            "details": record[2],
            "result": f"{record[3]} | Risk: {record[4]}",
            "date": record[5]
        })

    # Other saved activity
    activities = get_activity_history(username)

    for record in activities:
        history.append({
            "id": f"activity-{record[0]}",
            "type": record[1],
            "details": record[2] or "",
            "result": record[3] or "",
            "date": record[4]
        })

    # Latest activity first
    history.sort(
        key=lambda item: item["date"],
        reverse=True
    )

    return {
        "success": True,
        "username": username,
        "total_activities": len(history),
        "history": history
    }
