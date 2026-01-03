from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)  # student / mentor

class CourseProgress(Base):
    __tablename__ = "progress"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    course = Column(String)
    completed_lessons = Column(Integer)
    total_lessons = Column(Integer)
    time_spent = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
