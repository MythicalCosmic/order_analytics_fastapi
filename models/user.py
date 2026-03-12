from pydantic import BaseModel, Field, field_validator, EmailStr
from datetime import datetime


class User(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str | None = None
    password: str = Field(max_length=64, min_length=8)
    last_login = datetime | None = None
    last_login_ip = str | None = None
    created_at = datetime
    updated_at = datetime
    is_deleted = bool = False

    @field_validator('password')
    @classmethod
    def check_password(cls, v: str) -> str:
        if not any(char.isdigit() for char in v):
            raise ValueError("password must contain at least one number")
        return v
    

