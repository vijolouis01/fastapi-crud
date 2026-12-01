# FastAPI CRUD

A small CRUD API for managing users, built with FastAPI, SQLAlchemy, async PostgreSQL, and Pydantic.

## Requirements

- Python 3.10+
- PostgreSQL
- [`uv`](https://docs.astral.sh/uv/) (recommended)

## Setup

```bash
cp .env.example .env
```

Update `DATABASE_URL` in `.env` if needed:

```dotenv
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/fastapi_crud
```

Install dependencies and start the development server:

```bash
uv sync
uv run dev
```

The API is available at <http://localhost:8000>, and interactive documentation at:

- Swagger UI: <http://localhost:8000/docs>
- ReDoc: <http://localhost:8000/redoc>

## Production

```bash
uv run pro
```

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Health check |
| `POST` | `/users/` | Create a user |
| `GET` | `/users/` | List users with `skip` and `limit` |
| `GET` | `/users/{user_id}` | Get a user |
| `PUT` | `/users/{user_id}` | Replace a user's name and email |
| `DELETE` | `/users/{user_id}` | Delete a user |
