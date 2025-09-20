import uuid
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from com.jason.models.db.tables import DBUser
from com.jason.models.dto.request import Token, LoginUser, User, UserMsg
from com.jason.core.auth import verify_password, create_access_token, oauth2_scheme, settings, get_current_user
from com.jason.core.database import get_db
from com.jason.core.config import Settings
from com.jason.utils.log_utils import log as logging
from com.jason.core.ai.common_chain import common_chain, get_response

router = APIRouter()
router.prefix = Settings.API_V1_STR

@router.post("/token", response_model=Token)
async def login_for_access_token(
    form_data: LoginUser,
    db: Session = Depends(get_db)
):
    user = db.query(DBUser).filter(DBUser.username == form_data.username).first()
    logging.info(f"user: {user}")
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires,
    )
    return {"userId": user.id, "username": user.username, "access_token": access_token, "token_type": "bearer"}

@router.get("/users/me", response_model=User)
async def read_users_me(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.post("/chat")
async def chat(user_msg: UserMsg, current_user: User = Depends(get_current_user)):
    if not user_msg.session_id:
        raise HTTPException(status_code=500, detail="session_id is required")
    logging.info(f"user: {current_user.username}")
    config = {
        "configurable": {
            # 检查点由session_id访问
            "session_id": user_msg.session_id
        }
    }
    return get_response(user_msg.message, common_chain, config)

