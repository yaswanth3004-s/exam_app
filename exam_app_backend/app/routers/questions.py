from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.db import SessionLocal
from app.models import models
from app.schemas import schemas
from app.routers.users import get_current_user

router = APIRouter(prefix="/questions", tags=["Questions"])

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Admin only: Add a new question
@router.post("/", response_model=schemas.QuestionCreate)
def create_question(
    question: schemas.QuestionCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Only admin allowed
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can add questions")

    new_q = models.Question(
        section=question.section,
        question_text=question.question_text,
        option_a=question.option_a,
        option_b=question.option_b,
        option_c=question.option_c,
        option_d=question.option_d,
        correct_answer=question.correct_answer
    )
    db.add(new_q)
    db.commit()
    db.refresh(new_q)
    return new_q

# User: Get all questions for a section (without correct answers)
@router.get("/{section}", response_model=List[schemas.QuestionPublic])
def get_questions(
    section: schemas.SectionEnum,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    questions = db.query(models.Question).filter(models.Question.section == section).all()
    return questions

