# Libs
from pydantic import BaseModel, ConfigDict  # Pydantic


class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
