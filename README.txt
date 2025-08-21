
# 📝 Exam Application  

This project is a **full-stack aptitude exam application** built with:  
- **Backend** → FastAPI (Python)  
- **Frontend** → React + Vite  
- **Database** → SQLite (can be swapped to Postgres/MySQL)  
- **Authentication** → JWT-based login/register with role-based access (Admin/User)  
- **Features**:  
  - Login / Register  
  - Three rounds (General, Maths, Reasoning) with timers  
  - Autosave answers  
  - Email report to Admin after exam  
  - Admin Dashboard to view results  

---

## 🚀 Setup Instructions  

### 1️⃣ Clone the repo
On your new system:
```bash
git clone https://github.com/YOUR_USERNAME/exam-app.git
cd exam-app
```

---

### 2️⃣ Setup Backend (FastAPI)
```bash
cd backend
python -m venv venv
# Activate venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

Run backend:
```bash
uvicorn main:app --reload
```
Backend runs on → `http://127.0.0.1:8000`

---

### 3️⃣ Setup Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on → `http://localhost:5173`

---

### 4️⃣ Environment Variables  
Create a `.env` file in **backend/** folder with the following:

```
# JWT Secret
JWT_SECRET=your_jwt_secret_here

# Email settings
ADMIN_EMAIL=admin@example.com
EMAIL_USER=your_gmail@gmail.com
EMAIL_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

⚠️ **Important**:  
- Use a Gmail **App Password** (not your normal password).  
- `.env` is **not pushed to GitHub** (check `.gitignore`).  

---

### 5️⃣ Database Setup  
On first run, the database (`exam.db`) will be created automatically.  

Seed initial admin, users, and questions:
```bash
python seed.py
```

---

## 🧑‍💻 Usage  

- Register a new user → `/auth/register`  
- Login → `/auth/login` (returns JWT token)  
- User → Takes exam (3 rounds with timer)  
- Admin → Login with seeded admin, view dashboard, and check results  

---

## 📂 Project Structure  
```
exam-app/
│── backend/            # FastAPI backend
│   ├── main.py         # Entry point
│   ├── auth/           # Authentication & JWT
│   ├── exams/          # Exam logic & APIs
│   ├── admin/          # Admin dashboard APIs
│   ├── models/         # SQLAlchemy models
│   ├── database.py     # DB connection
│   ├── seed.py         # Seed admin, users, questions
│   ├── requirements.txt
│   └── .env (local only, not in git)
│
│── frontend/           # React frontend
│   ├── src/
│   │   ├── pages/      # Login, Exam, Admin, etc.
│   │   ├── components/ # Reusable UI components
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ✅ Next Steps  
- Pull repo on any machine → follow setup steps above.  
- Ensure `.env` is created manually on each system.  
- For production, deploy backend on **Railway/Render/Heroku** and frontend on **Vercel/Netlify**.  
