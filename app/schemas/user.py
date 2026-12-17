# Libs
from datetime import datetime  # Datetime
from typing import Optional  # Types

from pydantic import EmailStr  # Pydantic

# Application
from app.base.schema import BaseSchema  # Base: Schema


# این کلاس پایه است که ویژگی‌های مشترک را در آن قرار می‌دهیم
class UserBase(BaseSchema):
    email: EmailStr
    full_name: Optional[str] = None


# این مدل برای زمانی است که کاربر می‌خواهد ثبت‌نام کند (ورودی)
class UserCreate(UserBase):
    password: str  # در اینجا پسورد خام را می‌گیریم


# این مدل برای زمانی است که ما اطلاعات را به کاربر نشان می‌دهیم (خروجی)
class UserResponse(UserBase):
    id: int

    is_active: bool
    created_at: datetime
