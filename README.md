# ExamFlow – Examination Management Portal V2

ExamFlow is a local-demo-capable web application for managing examinations through three roles: Admin, Examiner and Student.

## Technology Stack
- Backend: Python and Flask REST API
- Frontend: Vue.js and JavaScript
- Styling: Bootstrap 5
- Database: SQLite
- Caching/message broker: Redis-compatible service (Memurai on Windows or Redis)
- Background processing: Celery and Celery Beat

## Main Features

### Admin
- View dashboard statistics.
- Manage courses, examinations, examiners and evaluation rubrics.
- Control slot-creation and student-booking windows.
- View slots and bookings; search student and examiner records.
- Reschedule bookings and reassign examiners.
- Publish examination results.
- Trigger examination reminders and generate scheduled reports.

### Examiner
- View dashboard information and assigned examinations.
- Create and manage examination slots.
- View students booked into slots.
- Evaluate students using examination rubrics.

### Student
- Register and log in.
- Browse examinations and available slots.
- Book and cancel slots.
- View booking history and published results.
- Request an examination-history CSV export.

## Project Structure

```text
ExamFlow_24f20049/
├── README.md
├── api.yaml
├── backend/
│   ├── app.py
│   ├── celery_app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── cache/
│   ├── database/
│   │   ├── connection.py
│   │   ├── init_db.py
│   │   └── schema.py
│   ├── routes/
│   └── tasks/
└── frontend/
    ├── package.json
    ├── package-lock.json
    ├── public/
    └── src/
```

The SQLite database is created and initialized programmatically by the backend database initialization module.

## Prerequisites
Install Python 3.10 or a compatible version supported by the backend dependencies, Node.js, npm, and Redis or Memurai. Git is optional.

Check the installed versions:

```cmd
python --version
node --version
npm --version
```

## Backend Setup
Open Command Prompt and navigate to the backend directory:

```cmd
cd path\to\ExamFlow_24f20049\backend
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Environment configuration
Create a `.env` file inside `backend` by copying `.env.example`. Configure the Flask secret, SQLite database path, Redis URL and, if email features are to be demonstrated, the SMTP settings and recipient email.

Do not submit a real `.env` file or expose passwords, SMTP app passwords, secret keys or other credentials. Submit `.env.example` with placeholder values.

### Start Redis or Memurai
Start the Redis-compatible service. On Windows with Memurai, check the connection using:

```cmd
memurai-cli ping
```

The expected response is `PONG`. If using Redis, use its corresponding service and CLI commands.

### Initialize the database
For a fresh setup, run this from the `backend` directory:

```cmd
python -m database.init_db
```

Follow the initialization prompts or environment configuration to create the initial Admin account. Do not rerun initialization against an existing database unless a fresh database is intended.

### Start Flask
From the `backend` directory:

```cmd
python app.py
```

Backend URL: `http://localhost:5000`  
Health check: `http://localhost:5000/api/health`

## Start Celery Services
Open a separate terminal for the worker:

```cmd
cd path\to\ExamFlow_24f20049\backend
.venv\Scripts\activate
celery -A celery_app:celery worker --pool=solo --loglevel=info
```

Open another terminal for Celery Beat:

```cmd
cd path\to\ExamFlow_24f20049\backend
.venv\Scripts\activate
celery -A celery_app:celery beat --loglevel=info
```

The worker executes queued tasks; Celery Beat schedules recurring tasks. Both should remain running for scheduled background processing. The configured schedule includes daily examination reminders at 8:00 AM and monthly examination reports on the first day of the month at 9:00 AM (Asia/Kolkata).

## Frontend Setup
Open another terminal:

```cmd
cd path\to\ExamFlow_24f20049\frontend
npm install
```

The frontend API base URL is configured through `VUE_APP_API_URL`. For local development, use:

```env
VUE_APP_API_URL=http://localhost:5000
```

Start Vue:

```cmd
npm run serve
```

Open `http://localhost:8080` in a browser.

## Running the Complete Application
Keep these processes/services running:
1. Redis or Memurai
2. Flask backend
3. Celery worker
4. Celery Beat
5. Vue frontend

Email delivery additionally requires valid SMTP configuration and network access.

## API Documentation
The OpenAPI definition is provided in `api.yaml` in the project root. It documents the principal REST API resources used by the Admin, Examiner and Student workflows.

## Submission Notes
- Include backend and frontend source code, `requirements.txt`, `package.json`, `package-lock.json`, database schema and initialization code.
- Include `.env.example`; do not include real credentials in `.env`.
- Exclude `.venv/`, `node_modules/`, `__pycache__/`, temporary logs and cache folders from the ZIP.
- Retain the SQLite database only if it contains intended demonstration data and no sensitive personal information.
- Follow the setup steps above to recreate the environment and run the application.

Project: ExamFlow – Examination Management Portal V2  
Programme: IIT Madras BS Degree Programme – Diploma Project
