from fastapi import APIRouter, Depends, HTTPException, Header
from typing import Optional
from app.services import auth as auth_utils
from app.services import store
from app.schemas.user import UserOut

router = APIRouter()


def get_current_user(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(status_code=401, detail="Invalid auth scheme")
    except ValueError:
        raise HTTPException(status_code=401, detail="Malformed authorization header")
    payload = auth_utils.decode_token(token)
    user_id = payload.get("sub")
    user = store.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    return user


@router.get("/me", response_model=UserOut)
def read_me(current=Depends(get_current_user)):
    return {"id": current["id"], "email": current["email"], "name": current.get("name"), "created_at": current.get("created_at")}


@router.patch("/me", response_model=UserOut)
def update_me(payload: dict, current=Depends(get_current_user)):
    # minimal update: name and email
    name = payload.get("name")
    email = payload.get("email")
    if email:
        email = email.strip().lower()
        existing = store.get_user_by_email(email)
        if existing and existing["id"] != current["id"]:
            raise HTTPException(status_code=409, detail="Email already in use")
        current["email"] = email
    if name is not None:
        current["name"] = name
    current["updated_at"] = __import__("datetime").datetime.utcnow()
    return {"id": current["id"], "email": current["email"], "name": current.get("name"), "created_at": current.get("created_at")}
