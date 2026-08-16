from typing import Optional

from fastapi import APIRouter, Depends, Request

from sqlalchemy.orm import Session
from sqlalchemy import or_

from database import get_db
from models.student import Student
from schemas.respone import SuccessRespone

router = APIRouter(prefix = "/students", tags = ["student"])

@router.get("")
def get_student(
    search: Optional[str],
    class_id: Optional[str],
    request: Request,
    db: Session = Depends(get_db)
):
    query = db.query()
    
    if search:
        query.filter(
            or_(
                Student.fullname.ilike(f"%{search}%"),
                Student.student_code.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%")
            )
        )
        
    if class_id:
        query.filter(Student.class_id == class_id)
        
    student = query.all()
    
    return SuccessRespone