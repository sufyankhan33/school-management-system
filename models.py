from database import Base
from sqlalchemy import Column, Integer, String

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    roll_no = Column(Integer, unique=True)
    marks = Column(Integer)
    grade = Column(String)