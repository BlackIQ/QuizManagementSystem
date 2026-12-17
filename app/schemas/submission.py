# Libs
from datetime import datetime  # Datetime
from typing import Optional  # Types

# Application
from app.base.schema import BaseSchema  # Base: Schema


class SubmissionCreate(BaseSchema):
    team_id: int
    question_id: int
    selected_option_id: int


class SubmissionUpdate(BaseSchema):
    answer: Optional[str] = None
    score: Optional[float] = None
    is_final: Optional[bool] = None


class SubmissionResponse(BaseSchema):
    id: int
    team_id: int
    question_id: int
    answer: Optional[str] = None
    score: float
    is_final: bool
    submitted_at: datetime
