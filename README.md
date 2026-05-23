# VaultAPI

Secure REST backend with JWT authentication, role-based access control, and PostgreSQL.

Built with FastAPI, SQLAlchemy, Alembic and Docker — designed to serve as a reliable foundation for any application that requires user management and protected resources.

---

## Features

- User registration and login with bcrypt password hashing
- JWT-based authentication with configurable token expiration
- Role-based access control (admin vs regular users)
- Full CRUD for user-owned resources with pagination and search
- Database migrations with Alembic
- Containerized with Docker Compose (app + PostgreSQL)
- 21 automated tests covering auth, permissions and business rules

---

## Tech Stack

- **Python 3.11** + **FastAPI**
- **PostgreSQL 16**
- **SQLAlchemy 2** + **Alembic**
- **Docker** + **Docker Compose**
- **JWT** (python-jose) + **bcrypt** (passlib)
- **pytest** + **httpx**

---

## Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/vaultapi.git
cd vaultapi

cp .env.example .env
docker compose up -d
```

API will be available at `http://localhost:8000`
Interactive docs at `http://localhost:8000/docs`

---

## Environment Variables

```env
DATABASE_URL=postgresql://apiuser:apipass@db:5432/apidb
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Create account |
| POST | `/auth/login` | Authenticate and get JWT token |

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users/me` | Get current user profile |
| PUT | `/users/me` | Update current user profile |
| GET | `/users/` | List all users *(admin only)* |
| DELETE | `/users/{id}` | Deactivate user *(admin only)* |

### Items
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/items/` | Create item |
| GET | `/items/` | List items with pagination and search |
| GET | `/items/{id}` | Get item by ID |
| PUT | `/items/{id}` | Update item |
| DELETE | `/items/{id}` | Delete item |

---

## Database Structure

```
users
├── id, name, email, hashed_password
├── is_active, is_admin
└── created_at, updated_at

items
├── id, title, description, price
├── owner_id → users.id
└── created_at, updated_at
```

---

## Running Tests

```bash
docker exec -it api_app pytest tests/ -v
```

---

## Project Structure

```
vaultapi/
├── src/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── auth/
│   │   ├── dependencies.py
│   │   └── security.py
│   ├── models/
│   │   ├── user.py
│   │   └── item.py
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── user.py
│   │   └── item.py
│   └── routers/
│       ├── auth.py
│       ├── users.py
│       └── items.py
├── migrations/
├── tests/
├── docker/
│   └── Dockerfile
├── docker-compose.yml
└── .env.example
```
