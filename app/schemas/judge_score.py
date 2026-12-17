# Libs
from typing import Optional  # Types

# Application
from app.base.schema import BaseSchema  # Base: Schema


class JudgeScoreCreate(BaseSchema):
    submission_id: int
    
    score: float
    comment: Optional[str] = None


class JudgeScoreUpdate(BaseSchema):
    score: Optional[float] = None
    comment: Optional[str] = None
