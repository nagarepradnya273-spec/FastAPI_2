from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, SessionLocal
import models
from schemas import StudentCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Student Management API is working!"}


@app.post("/students")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(
        name=student.name,
        email=student.email,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student



# from fastapi import FastAPI
# from database import engine, Base
# import models

# Base.metadata.create_all(bind=engine)

# app = FastAPI()


# @app.get("/")
# def home():
#     return {"message": "Student Management API is working!"}