from fastapi import FastAPI
from app.database.db import engine
from app.models import models
from app.routers import users, questions, exams, admin 
from app.routers import users, questions, exams
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Exam Application API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # restrict to frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(admin.router)
app.include_router(users.router)
app.include_router(questions.router)
app.include_router(exams.router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Exam Application API 🧠"}

