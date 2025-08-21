import os
from app.email.mail_service import send_email
from fastapi import BackgroundTasks
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.models import models
from app.schemas import schemas
from app.routers.users import get_current_user



router = APIRouter(prefix="/exam", tags=["Exam"])

# DB Session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1️⃣ Save answer for a question (autosave or normal save)
@router.post("/save-answer")
def save_answer(
    payload: schemas.ResponseCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Check if already answered -> update it, else insert new
    existing = db.query(models.Response).filter(
        models.Response.user_id == current_user.id,
        models.Response.question_id == payload.question_id
    ).first()

    # Determine correctness
    question = db.query(models.Question).filter(models.Question.id == payload.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    is_correct = None
    if payload.answer_given:
        is_correct = (payload.answer_given.upper() == question.correct_answer.upper())

    if existing:
        existing.answer_given = payload.answer_given
        existing.is_correct = is_correct
    else:
        new_resp = models.Response(
            user_id=current_user.id,
            question_id=payload.question_id,
            answer_given=payload.answer_given,
            is_correct=is_correct,
            section=payload.section
        )
        db.add(new_resp)

    db.commit()
    return {"message": "Answer saved"}

# 2️⃣ Submit section and generate result
@router.post("/submit-section/{section}")
def submit_section(
    section: schemas.SectionEnum,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Check if already submitted
    existing_result = db.query(models.Result).filter(
        models.Result.user_id == current_user.id,
        models.Result.section == section
    ).first()
    if existing_result:
        raise HTTPException(status_code=400, detail="Section already submitted")

    responses = db.query(models.Response).filter(
        models.Response.user_id == current_user.id,
        models.Response.section == section
    ).all()

    total = db.query(models.Question).filter(models.Question.section == section).count()
    attempted = len([r for r in responses if r.answer_given])
    correct = len([r for r in responses if r.is_correct])
    blank = total - attempted
    percentage = (correct / total) * 100 if total > 0 else 0

    # Save result
    result = models.Result(
        user_id=current_user.id,
        section=section,
        attempted=attempted,
        blank=blank,
        correct=correct,
        percentage=percentage
    )
    db.add(result)
    db.commit()

    # Send Email Securely via ENV
    admin_email = os.getenv("ADMIN_EMAIL")
    body = f"User {current_user.username} completed section {section}.\n" \
           f"Attempted: {attempted}, Correct: {correct}, Blank: {blank}, Percentage: {percentage}%"
    background_tasks.add_task(send_email, f"Section {section} Result", body, admin_email)

    return {
        "message": "Section submitted",
        "result": {
            "attempted": attempted,
            "correct": correct,
            "blank": blank,
            "percentage": percentage
        }
    }

# Add this at bottom of exams.py
@router.get("/completed-sections")
def completed_sections(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    results = db.query(models.Result).filter(models.Result.user_id == current_user.id).all()
    completed = [res.section for res in results]
    return {"completed": completed}


