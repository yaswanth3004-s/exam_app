from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum, Float
from sqlalchemy.orm import relationship
from app.database.db import Base
import enum

# Section Enum
class SectionEnum(str, enum.Enum):
    GENERAL = "GENERAL"
    MATHS = "MATHS"
    REASONING = "REASONING"

# User table
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="user")  # 'user' or 'admin'

    responses = relationship("Response", back_populates="user")
    results = relationship("Result", back_populates="user")


# Questions table
class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, index=True)
    section = Column(Enum(SectionEnum), nullable=False)
    question_text = Column(String, nullable=False)
    option_a = Column(String, nullable=False)
    option_b = Column(String, nullable=False)
    option_c = Column(String, nullable=False)
    option_d = Column(String, nullable=False)
    correct_answer = Column(String, nullable=False)  # 'A', 'B', 'C', or 'D'

# Response table (user answers)
class Response(Base):
    __tablename__ = "responses"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    answer_given = Column(String, nullable=True)  # can be null if unanswered
    is_correct = Column(Boolean, nullable=True)
    section = Column(Enum(SectionEnum), nullable=False)

    user = relationship("User", back_populates="responses")
    question = relationship("Question")

# Result summary per section
class Result(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    section = Column(Enum(SectionEnum), nullable=False)
    attempted = Column(Integer)
    blank = Column(Integer)
    correct = Column(Integer)
    percentage = Column(Float)

    user = relationship("User", back_populates="results")

