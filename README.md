
# OmniTask & Memory Vault API

A secure REST API built using FastAPI and PostgreSQL for managing users, workspaces, tasks, and persistent memory notes.

Designed as a backend foundation for future AI assistants and agent-based applications.

## Features

- User registration and authentication
- Secure password hashing using bcrypt
- JWT-based authentication
- Protected API endpoints
- Workspace creation and management
- Task management with status and priority
- Task filtering by status and priority
- Persistent memory notes
- Memory categorization and retrieval
- Ownership-based access control
- PostgreSQL database integration
- Database migrations using Alembic
- Automatic API documentation using Swagger UI

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM |
| Pydantic | Data validation |
| Alembic | Database migrations |
| Passlib / bcrypt | Password hashing |
| Python-JOSE | JWT authentication |

## Architecture

```mermaid
flowchart TD
    A[Client / AI Assistant] --> B[FastAPI]
    B --> C[JWT Authentication]
    C --> D[API Routers]
    D --> E[Services / Business Logic]
    E --> F[SQLAlchemy ORM]
    F --> G[(PostgreSQL)]
```

## Project Structure

```text
app/
├── core/
├── models/
├── schemas/
├── routers/
├── main.py
├── database.py
└── dependencies.py

alembic/
tests/
```

## API Modules

### Authentication
- POST /auth/register
- POST /auth/login

### Users
- GET /users/me

### Workspaces
- POST /workspaces/
- GET /workspaces/
- GET /workspaces/{workspace_id}
- PATCH /workspaces/{workspace_id}
- DELETE /workspaces/{workspace_id}

### Tasks
- POST /workspaces/{workspace_id}/tasks
- GET /workspaces/{workspace_id}/tasks
- GET /tasks/{task_id}
- PATCH /tasks/{task_id}
- DELETE /tasks/{task_id}

### Memory Notes
- POST /workspaces/{workspace_id}/memories
- GET /workspaces/{workspace_id}/memories
- GET /memories/{memory_id}
- PATCH /memories/{memory_id}
- DELETE /memories/{memory_id}

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/omnitask-memory-vault.git
cd omnitask-memory-vault
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure your PostgreSQL connection and authentication settings.

### 5. Create the database

Create a PostgreSQL database named `omnitask_db`, or configure another database name in your environment variables.

### 6. Run database migrations

```bash
alembic upgrade head
```

### 7. Start the server

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Security

- Passwords are stored as hashes, not plain text.
- JWT tokens protect private endpoints.
- Workspace ownership is checked before accessing associated resources.
- Environment secrets are kept outside source control.

## Future Improvements

- Semantic memory using embeddings and pgvector
- AI-powered natural language task creation
- LangGraph agent integration
- Background task processing
- Redis-based caching
- Automated test coverage

## Author

Devesh Ingale

GitHub: https://github.com/devesh-cmyk-zok

LinkedIn: https://linkedin.com/in/devesh-ingale-2a803027

