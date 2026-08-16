from pydantic import BaseModel, ConfigDict

class ClassroomRespone(BaseModel):
    class_code: str
    class_name: str
    status: str
    max_student: int
    
    model_config = ConfigDict(from_attributes = True)