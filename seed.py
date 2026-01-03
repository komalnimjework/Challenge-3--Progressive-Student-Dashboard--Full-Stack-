from database import SessionLocal, engine
from models import Base, User, CourseProgress
from auth import hash_password

Base.metadata.create_all(bind=engine)
db = SessionLocal()

user = User(email="student@test.com", password=hash_password("1234"), role="student")
db.add(user)
db.commit()

progress = CourseProgress(
    user_id=1,
    course="Machine Learning",
    completed_lessons=6,
    total_lessons=10,
    time_spent=12.5
)

db.add(progress)
db.commit()
db.close()
