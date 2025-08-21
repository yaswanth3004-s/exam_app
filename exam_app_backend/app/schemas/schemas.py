from pydantic import BaseModel, EmailStr
from typing import List, Optional
from enum import Enum

# Reuse the same enum for section choices
class SectionEnum(str, Enum):
    GENERAL = "GENERAL"
    MATHS = "MATHS"
    REASONING = "REASONING"

# ====================== User Schemas =======================

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    role: str

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    username: str
    password: str

# ===================== Question Schemas ====================

class QuestionBase(BaseModel):
    section: SectionEnum
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_answer: str  # Only for admin creation

class QuestionCreate(QuestionBase):
    pass

class QuestionPublic(BaseModel):
    id: int
    section: SectionEnum
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str

    class Config:
        orm_mode = True

# ================== Response & Result Schemas ===============

class ResponseCreate(BaseModel):
    question_id: int
    answer_given: Optional[str] = None
    section: SectionEnum

class ResultCreate(BaseModel):
    section: SectionEnum
    attempted: int
    blank: int
    correct: int
    percentage: float

