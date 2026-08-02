# FastAPI + PostgreSQL User Management API

A lightweight backend REST API built with **FastAPI** and **PostgreSQL**, using **SQLAlchemy** as the ORM. Supports full CRUD operations on user records, with a simple **role-based access control (RBAC)** check protecting destructive actions.

## Features

- ✅ Create, read, update, and delete (CRUD) user records
- ✅ PostgreSQL database integration via SQLAlchemy ORM
- ✅ Role-based access control — only `admin` role can delete users
- ✅ Auto-generated interactive API docs (Swagger UI) via FastAPI
- ✅ Clean separation of concerns: models, database config, and route logic

## Tech Stack

| Layer      | Technology            |
|------------|------------------------|
| Framework  | FastAPI                |
| Database   | PostgreSQL              |
| ORM        | SQLAlchemy              |
| Validation | Pydantic                |
| Language   | Python 3               |

## Project Structure

```
├── main.py         # FastAPI app, routes, and RBAC logic
├── models.py        # SQLAlchemy ORM model for User
├── database.py       # Database engine and session configuration
└── .gitignore
```

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/parameshAI/FASAPI-POSTGRESQL.git
cd FASAPI-POSTGRESQL
```

### 2. Install dependencies
```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv
```

### 3. Configure your database connection
Create a `.env` file in the project root (do **not** commit this file):
```
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/user_db
```

Update `database.py` to load it from the environment instead of hardcoding it:
```python
import os
from dotenv import load_dotenv
load_dotenv()

URL_DATABASE = os.getenv("DATABASE_URL")
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

The API will be live at `http://127.0.0.1:8000`, with interactive docs at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint            | Description                          | Access        |
|--------|----------------------|---------------------------------------|---------------|
| GET    | `/`                  | Health check                          | Public        |
| POST   | `/users/`            | Create a new user                     | Public        |
| GET    | `/users/`            | List all users                        | Public        |
| PUT    | `/users/{user_id}`   | Update a user's details               | Public        |
| DELETE | `/users/{user_id}`   | Delete a user                         | Admin only (`user-role: admin` header) |

## Example Request

```bash
curl -X POST http://127.0.0.1:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Paramesh", "address": "Trichy", "role": "admin"}'
```

## What I Learned

- Structuring a FastAPI project with clean separation between routes, models, and database config
- Using SQLAlchemy's session/dependency pattern (`Depends(get_db)`) for safe database access per request
- Implementing lightweight, header-based role checks to gate sensitive operations
- Managing secrets safely with environment variables instead of hardcoding credentials

## Future Improvements

- [ ] Replace header-based role check with proper JWT authentication
- [ ] Add request/response validation with more detailed Pydantic schemas
- [ ] Add unit tests with `pytest`
- [ ] Add Alembic migrations for schema versioning

## Author

**Parameshwar D.**
B.Sc. Artificial Intelligence & Machine Learning, St. Joseph's College (Autonomous), Tiruchirappalli
[GitHub](https://github.com/parameshAI) · [LinkedIn](https://linkedin.com/in/parameshwar-d-612b06391)
