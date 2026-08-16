from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Literal

from schemas.classroom import ClassroomRespone

class StudentCreate(BaseModel):
    student_id : str = Field(..., min_length = 3, max_length = 20)
    fullname : str = Field(..., min_length = 2, max_length = 100)
    email : EmailStr
    age : int = Field(..., ge = 16, le = 60)
    gender : Literal["Male", "Female", "Other"]
    class_id : int = Field(..., gt = 1)
    
class StudentRespone(BaseModel):
    student_code: str
    fullname: str
    email: str
    age: int
    gender: str
    classroom: ClassroomRespone
    
    model_config = ConfigDict(from_attributes = True)