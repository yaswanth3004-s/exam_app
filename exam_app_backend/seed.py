from app.database.db import SessionLocal, engine
from app.models import models
from app.auth.security import hash_password

# Create tables
models.Base.metadata.create_all(bind=engine)

db = SessionLocal()

# ========= USERS ============
admin_user = models.User(
    username="admin",
    email="admin@example.com",
    password_hash=hash_password("admin123"),
    role="admin"
)

normal_user = models.User(
    username="user",
    email="user@example.com",
    password_hash=hash_password("user123"),
    role="user"
)

# Remove old users & questions (optional clean slate)
db.query(models.User).delete()
db.query(models.Question).delete()
db.query(models.Response).delete()
db.query(models.Result).delete()

db.add_all([admin_user, normal_user])
db.commit()

# ========= QUESTIONS =========
questions = [
    # General Section
    models.Question(
        section="GENERAL",
        question_text="What is the capital of France?",
        option_a="Berlin",
        option_b="Madrid",
        option_c="Paris",
        option_d="Rome",
        correct_answer="C"
    ),
    models.Question(
        section="GENERAL",
        question_text="Which planet is known as the Red Planet?",
        option_a="Earth",
        option_b="Mars",
        option_c="Jupiter",
        option_d="Venus",
        correct_answer="B"
    ),
    # Maths Section (including one hard question)
    models.Question(
        section="MATHS",
        question_text="What is 12 * 8?",
        option_a="96",
        option_b="108",
        option_c="88",
        option_d="86",
        correct_answer="A"
    ),
    models.Question(
        section="MATHS",
        question_text="Solve for x: 2x + 3 = 9",
        option_a="2",
        option_b="3",
        option_c="4",
        option_d="6",
        correct_answer="C"
    ),
    models.Question(
        section="MATHS",
        question_text="Hard: If f(x) = x² + 3x + 2, what is f(-2)?",
        option_a="2",
        option_b="0",
        option_c="-2",
        option_d="-4",
        correct_answer="B"
    ),
    # Reasoning Section
    models.Question(
        section="REASONING",
        question_text="Find the next number in the series: 2, 4, 8, 16, __?",
        option_a="18",
        option_b="24",
        option_c="32",
        option_d="64",
        correct_answer="C"
    ),
    models.Question(
        section="REASONING",
        question_text="If CAT = 24 and DOG = 26, what is the value of FISH?",
        option_a="40",
        option_b="42",
        option_c="44",
        option_d="48",
        correct_answer="B"
    ),
]

db.add_all(questions)
db.commit()
db.close()

print("✅ Database seeded with admin, user and questions.")

