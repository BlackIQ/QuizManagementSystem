# Application
from app.base.schema import BaseSchema  # Base: Schema


class Token(BaseSchema):
    access_token: str
    token_type: str = "bearer"
