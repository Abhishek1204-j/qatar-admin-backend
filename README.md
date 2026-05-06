# Qatar Foundation Admin Portal — Backend

A Flask-based backend for the CertifyMe Qatar Foundation Admin Portal, providing secure authentication and opportunity management APIs.

## Tech Stack
- **Python 3.10+** / **Flask 3.x**
- **SQLAlchemy** (SQLite default, PostgreSQL-ready)
- **Flask-JWT-Extended** (token auth)
- **Flask-Bcrypt** (password hashing)
- **Flask-Migrate** (database migrations)

## Project Structure
```
├── app/
│   ├── __init__.py          # App factory
│   ├── extensions.py        # Flask extensions
│   ├── models/              # SQLAlchemy models
│   │   ├── admin.py         # Admin user model
│   │   └── opportunity.py   # Opportunity model
│   ├── routes/              # API blueprints
│   │   ├── auth.py          # /api/signup, /login, /forgot-password
│   │   ├── opportunities.py # /api/opportunities CRUD
│   │   └── pages.py         # Serves frontend HTML
│   ├── services/            # Business logic
│   │   ├── auth_service.py
│   │   └── opportunity_service.py
│   └── utils/
│       └── validators.py    # Input validation
├── frontend/sky/            # Frontend (HTML/CSS/JS)
├── config.py                # Environment config
├── run.py                   # Entry point
└── requirements.txt
```

## Setup

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
python run.py
```

Open http://localhost:5000 in your browser.

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/signup` | No | Create admin account |
| POST | `/api/login` | No | Authenticate, get JWT |
| POST | `/api/forgot-password` | No | Request password reset |
| POST | `/api/reset-password/<token>` | No | Reset password |
| GET | `/api/me` | JWT | Get current admin |
| GET | `/api/opportunities` | JWT | List admin's opportunities |
| POST | `/api/opportunities` | JWT | Create opportunity |
| GET | `/api/opportunities/<id>` | JWT | Get single opportunity |
| PUT | `/api/opportunities/<id>` | JWT | Update opportunity |
| DELETE | `/api/opportunities/<id>` | JWT | Delete opportunity |

## Key Features
- **Admin isolation** — each admin sees only their own opportunities
- **Bcrypt password hashing** — secure credential storage
- **JWT authentication** — with "Remember Me" support (30-day tokens)
- **Password reset tokens** — 1-hour expiry, logged to console
- **Input validation** — server-side for all endpoints
