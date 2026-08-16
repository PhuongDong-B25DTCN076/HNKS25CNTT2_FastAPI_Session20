from datetime import datetime
from pydantic import BaseModel
from schemas.student import StudentRespone

class SuccessRespone(BaseModel):
    status_code: int
    message: str
    data: StudentRespone
    error: None
    timestamp: datetime
    path: str