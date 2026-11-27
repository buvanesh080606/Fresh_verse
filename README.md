# FreshVerse — AI-Powered Smart Campus Portal

**Everything You Need. From Day One.**

FreshVerse is a full-stack smart campus management and student companion platform designed for Indian engineering colleges. It combines **Day-Order timetables**, **AI-powered document parsing (Gemini 2.5 Flash)**, a **context-aware campus AI chat assistant**, **transport & hostel directories**, **clubs & events management**, and **role-based administration** with **Google OAuth 2.0** and **JWT authentication**.

---

## Live Deployment

| Service | URL |
| :--- | :--- |
| **Live Web App (Vercel)** | https://fresh-verse-five.vercel.app/ |
| **Backend API (Render)** | https://freshverse-2e0w.onrender.com |
| **API Config / Health Check** | https://freshverse-2e0w.onrender.com/api/v1/auth/config/ |
| **Database** | NeonDB (Serverless PostgreSQL) |

---

## Evaluation / Demo Accounts

The live deployment is pre-seeded with realistic campus data (55 Day-Order timetable slots, 24 bus routes, 6 hostels, 13 campus directory locations, 18 academic calendar entries, 8 clubs & committees, and 12 faculty records). You can sign in directly with Google or click any seeded account in the **Evaluation Accounts** footer on the login page:

| Role | Email | Password | Access Level |
| :--- | :--- | :--- | :--- |
| **Student 1** | `student1@freshverse.in` | `Fresh@123` | CSE(AI&ML) Sem V student dashboard, timetable, AI chat, clubs, events |
| **Student 2** | `student2@freshverse.in` | `Fresh@123` | CSE Sem III student dashboard |
| **Student 3** | `student3@freshverse.in` | `Fresh@123` | ECE Sem I day-scholar dashboard |
| **Student 4** | `student4@freshverse.in` | `Fresh@123` | IT Sem V student dashboard |
| **Admin** | `admin1@freshverse.in` | `Fresh@123` | Admin dashboard, approvals, timetable/event/directory management |
| **Superadmin 1** | `superadmin@freshverse.in` | `Fresh@123` | Full superadmin access (manage students & secondary admins) |
| **Superadmin 2** | `superadmin2@freshverse.in` | `Fresh@123` | Full superadmin access |

---

## Key Features

### Student Experience
- **Personalized Dashboard:** At-a-glance view of today's classes, next upcoming period, campus announcements, and events.
- **Day-Order Timetable Grid (I–V):** Supports Indian college Day Order scheduling (Periods 1–8, labs, breaks, and lunch) filtered by department, semester, section, and batch.
- **FreshVerse AI Campus Assistant:** Conversational RAG assistant powered by **Gemini 2.5 Flash** that answers natural-language questions about your timetable, faculty cabins, bus routes, hostels, events, and circulars.
- **Transport Directory & Sign-Up Route Selection:** Browse 24 campus bus routes with stop-by-stop timings and blocks served; students can also choose their preferred route directly during Sign Up and Onboarding.
- **Campus & Hostels Directory:** Searchable directory of academic blocks, labs, administrative offices, utilities, and boys/girls hostels with warden contacts and rules.
- **Academic Calendar:** Semester schedule with Day Orders, internal assessments (CIA), holidays, and exams.
- **Clubs & Committees Hub:** Explore campus clubs and submit membership applications with status tracking.
- **Events & Announcements:** Register for campus events with poster previews and receive department-targeted circulars and email notifications.

### Admin & Superadmin Panel
- **AI Document & Timetable Parser:** Upload timetable, faculty, academic calendar, or event poster images/PDFs — **Gemini 2.5 Flash Vision** extracts structured JSON ready to review and publish straight into the database.
- **User Access Approvals:** Approve, revoke, or manage student registrations; Superadmins can also approve/revoke secondary administrators and toggle Superadmin privileges.
- **Full Campus CRUD:** Dedicated admin managers for Timetables, Events, Announcements, Transport Routes, Campus Directory, Academic Calendar, Hostels, Clubs, and Faculty.
- **Automated Email Notifications:** Supports direct SMTP or **Resend API** delivery for registration alerts, event confirmations, club applications, and admin activity logs.

### Authentication & Security
- **Google OAuth 2.0 (Google Identity Services):** One-click sign-in with backend `id_token` verification (`aud` & `email_verified` checks) and automatic linking for existing accounts.
- **Email + Password Auth with JWT:** Access & refresh tokens via `djangorestframework-simplejwt` with automatic refresh interceptors on the frontend.
- **Role-Based Route Guards:** Enforced onboarding (`/onboard`), approval checks (`/pending-approval`), and Student / Admin / Superadmin role separation.

---

## Tech Stack

- **Frontend:** React 19, Vite 8, Tailwind CSS v4, React Router v7, Axios, Framer Motion, Chart.js, Lucide React
- **Backend:** Django 6, Django REST Framework, SimpleJWT, Django CORS Headers, WhiteNoise, Gunicorn
- **Database:** NeonDB (PostgreSQL via `psycopg2-binary` & `dj-database-url` with SSL & pooled-connection support)
- **AI Engine:** Google Gemini REST API (`gemini-2.5-flash` with `gemini-2.0-flash` fallback) for RAG Chat & Multimodal Document Parsing
- **Email:** Resend API + SMTP fallback
- **Hosting:** Vercel (Frontend) & Render (Backend)

---

## Project Structure

```text
Fresh_verse/
├── runtime.txt
└── portal/
    ├── backend/
    │   ├── academic/         # Timetable, Faculty, StudentProfile models & APIs
    │   ├── ai_engine/        # Gemini 2.5 Flash chat assistant & vision document parser
    │   ├── authentication/   # Custom User model, Google OAuth, JWT, admin approvals
    │   ├── core/             # Hostels, BusRoutes, CampusInfo, AcademicCalendar, Clubs, Notifications
    │   ├── events/           # Campus Events, Event Registrations, Circular Announcements
    │   ├── freshverse/       # Django settings (NeonDB/PostgreSQL), URLs, WSGI/ASGI
    │   ├── utils/            # Email delivery (SMTP/Resend) & role permissions
    │   ├── seed_demo_data.py # Idempotent NeonDB/PostgreSQL seed script
    │   ├── render.yaml       # Render deployment blueprint
    │   └── requirements.txt
    └── frontend/
        ├── public/
        ├── src/
        │   ├── components/   # Layout (Navbar, Sidebar), RouteGuard, UI primitives
        │   ├── context/      # AuthContext, ThemeContext
        │   ├── features/     # auth, dashboard, timetable, chat, events, clubs, transport, faculty, campus, admin-panel
        │   └── utils/        # Axios API client & media URL helpers
        ├── vercel.json
        └── package.json
```

---

## Local Development Setup

### Prerequisites
- Python **3.12+**
- Node.js **20+** & npm
- A PostgreSQL / **NeonDB** connection string (or leave `DATABASE_URL` empty to fall back to local SQLite)

### 1. Clone the Repository
```bash
git clone https://github.com/buvanesh080606/Fresh_verse.git
cd Fresh_verse
```

### 2. Backend Setup (Django)
```bash
cd portal/backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

Create `portal/backend/.env`:
```env
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://<user>:<password>@<neon-host>/neondb?sslmode=require
MOCK_AUTH_MODE=False
GOOGLE_CLIENT_ID=<your-google-oauth-web-client-id>.apps.googleusercontent.com
GEMINI_API_KEY=<your-gemini-api-key>
RESEND_API_KEY=<your-resend-api-key>
```

Run migrations, seed demo data, and start the backend server:
```bash
python manage.py migrate
python seed_demo_data.py
python manage.py runserver 127.0.0.1:8000
```

### 3. Frontend Setup (React + Vite)
```bash
cd portal/frontend
npm install
npm run dev
```

Open **http://localhost:5173** in your browser.
*(For Google Sign-In locally, add `http://localhost:5173` and `http://127.0.0.1:5173` under **Authorised JavaScript origins** in your Google Cloud Console OAuth 2.0 Web Client.)*

---

## Deployment Overview

### Backend on Render
- **Root Directory:** `portal/backend`
- **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --no-input`
- **Start Command:** `python manage.py migrate && gunicorn freshverse.wsgi:application`
- **Environment Variables:** `PYTHON_VERSION=3.12.10`, `DEBUG=False`, `SECRET_KEY`, `DATABASE_URL`, `MOCK_AUTH_MODE=False`, `GOOGLE_CLIENT_ID`, `GEMINI_API_KEY`, `RESEND_API_KEY`
- **Health Check / UptimeRobot Path:** `/api/v1/auth/config/` *(returns `200 OK` without waking NeonDB)*

### Frontend on Vercel
- **Root Directory:** `portal/frontend`
- **Environment Variable:** `VITE_API_BASE_URL=https://freshverse-2e0w.onrender.com`
- **SPA Routing:** Handled via `portal/frontend/vercel.json`

---

## Author

Built by **Buvanesh** ([buvanesh080606](https://github.com/buvanesh080606)).
