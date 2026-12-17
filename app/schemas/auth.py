# Libs
from pydantic import EmailStr  # Pydantic

# Application
from app.base.schema import BaseSchema  # Base: Schema


class UserRegister(BaseSchema):
    full_name: str
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseSchema):
    username: str
    password: str


class Token(BaseSchema):
    access_token: str
    token_type: str
