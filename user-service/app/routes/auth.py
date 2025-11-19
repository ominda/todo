from fastapi import APIRouter, HTTPException, status
from app.schemas.user import UserCreate, Token
from app.services import auth as auth_utils
from app.services import store
from app.schemas.user import UserOut

router = APIRouter()


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate):
    email = user.email.strip().lower()
    if store.get_user_by_email(email):
        raise HTTPException(status_code=409, detail="Email already registered")
    pw_hash = auth_utils.hash_password(user.password)
    created = store.create_user(email=email, password_hash=pw_hash, name=user.name)
    return {
        "id": created["id"],
        "email": created["email"],
        "name": created.get("name"),
        "created_at": created.get("created_at"),
    }


@router.post("/login", response_model=Token)
def login(form_data: UserCreate):
    # login only requires email and password; name ignored
    email = form_data.email.strip().lower()
    user = store.get_user_by_email(email)
    if not user or not auth_utils.verify_password(form_data.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token, expires_in = auth_utils.create_access_token(user["id"]) 
    return {"access_token": token, "expires_in": expires_in}
