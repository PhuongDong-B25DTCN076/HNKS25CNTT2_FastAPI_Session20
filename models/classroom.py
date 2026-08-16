from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship

from base import Base

class Classroom(Base):
    __tablename__ = "classrooms"
    
    id = Column(Integer, index = True, primary_key = True, autoincrement = True)
    class_code = Column(String(50), nullable = False, unique = True)
    class_name = Column(String(100), nullable = False, unique = True)
    max_students = Column(Integer, nullable = False)
    status = Column(String(10), default = "Active")
    
    students = relationship("Student", back_populates = "classroom")