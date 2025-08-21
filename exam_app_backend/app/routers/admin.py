from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database.db import SessionLocal
from app.models import models
from app.schemas import schemas
from app.routers.users import get_current_user

router = APIRouter(prefix="/admin", tags=["Admin"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Admin only check
def require_admin(current_user = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

# Get all users
@router.get("/users")
def get_all_users(db: Session = Depends(get_db), admin = Depends(require_admin)):
    return db.query(models.User).all()

# Get all results
@router.get("/results")
def get_all_results(db: Session = Depends(get_db), admin = Depends(require_admin)):
    results = db.query(models.Result).all()
    output = []
    for res in results:
        user = db.query(models.User).filter(models.User.id == res.user_id).first()
        output.append({
            "username": user.username,
            "section": res.section,
            "attempted": res.attempted,
            "correct": res.correct,
            "blank": res.blank,
            "percentage": res.percentage
        })
    return output
