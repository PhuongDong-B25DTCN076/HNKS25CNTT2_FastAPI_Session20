from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from base import Base

class Student(Base):
    id = Column(Integer, index = True, primary_key = True, autoincrement = True)
    student_code = Column(String, nullable = False, unique = True)
    fullname = Column(String(100), nullable = False)
    email = Column(String(50), nullable = False)
    age = Column(Integer, nullable = False)
    gender = Column(String(10), nullable = False)
    
    class_id = Column(Integer, ForeignKey("classrooms.id"), nullable = False)
    classroom = relationship("Classroom", back_populates = "students")