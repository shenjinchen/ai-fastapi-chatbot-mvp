from typing import Optional
from pydantic import BaseModel

class LoginUser(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    username: str
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class User(BaseModel):
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    disabled: Optional[bool] = None

class UserInDB(User):
    hashed_password: str

class UserMsg(BaseModel):
    message: str
    session_id: str