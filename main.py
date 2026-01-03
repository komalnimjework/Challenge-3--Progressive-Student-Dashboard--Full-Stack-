from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, CourseProgress
from auth import verify, create_token
import pandas as pd

app = FastAPI()

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@app.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify(password, user.password):
        return {"error": "Invalid credentials"}
    return {"token": create_token(email), "role": user.role}

@app.get("/dashboard/{user_id}")
def dashboard(user_id: int, db: Session = Depends(get_db)):
    data = db.query(CourseProgress).filter(CourseProgress.user_id == user_id).all()
    return data

@app.get("/recommend/{user_id}")
def recommend(user_id: int, db: Session = Depends(get_db)):
    p = db.query(CourseProgress).filter(CourseProgress.user_id == user_id).first()
    if p.completed_lessons / p.total_lessons < 0.7:
        return {"recommendation": "Focus on remaining core lessons"}
    return {"recommendation": "Start advanced projects"}
