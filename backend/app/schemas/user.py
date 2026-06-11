from pydantic import BaseModel, ConfigDict
from typing import Optional

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int | None = None
    requires_password_change: bool
    is_2fa_enabled: bool
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
    requires_password_change: bool = False

class PasswordChange(BaseModel):
    old_password: str
    new_password: str

class TOTPVerify(BaseModel):
    token: str
