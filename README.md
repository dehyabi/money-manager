# 💰 Money Manager API

A simple **FastAPI backend** for managing personal finance data (transactions, categories, balances).
Built with **FastAPI**, **PostgreSQL**, and **Docker**.

This repository is intended to be used as a **backend API**, for example consumed by a **Next.js frontend (separate repo)**.

---

## ✨ Features

* FastAPI (async, fast, modern)
* PostgreSQL database
* SQLAlchemy ORM
* Alembic-ready (migrations)
* Docker & docker-compose
* Environment-based configuration
* Ready for cloud deployment (AWS / Fly.io / Railway)

---

## 🧱 Tech Stack

* **Backend**: FastAPI
* **Database**: PostgreSQL
* **ORM**: SQLAlchemy
* **Server**: Uvicorn
* **Containerization**: Docker, Docker Compose

---

## 📁 Project Structure

```
.
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── database.py      # DB connection & session
│   ├── models/          # SQLAlchemy models
│   ├── routers/         # API routes
│   └── schemas/         # Pydantic schemas
│
├── docker-compose.yml
├── Dockerfile
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Environment Variables

Create a `.env` file based on `.env.example`:

```
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/money_manager
```

> ⚠️ `.env` is **not committed** to GitHub

---

## 🐳 Run with Docker (Recommended)

### 1️⃣ Build & start containers

```bash
docker compose up --build
```

### 2️⃣ API will be available at

```
http://localhost:8000
```

### 3️⃣ API docs

* Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🐘 Access PostgreSQL

From host:

```bash
psql -h localhost -p 5432 -U postgres -d money_manager
```

From Docker:

```bash
docker exec -it money_manager_db psql -U postgres -d money_manager
```

---

## 🔗 Frontend Integration (Next.js)

This API is designed to be consumed by a **separate Next.js repository**.

Example environment variable in Next.js:

```
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

Example request:

```ts
fetch(`${process.env.NEXT_PUBLIC_API_URL}/transactions`)
```

---

## 🔒 CORS Configuration

Make sure CORS is enabled in `main.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] ,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Restrict origins in production.

---

## 🚀 Deployment Options

* **Cheapest**: AWS EC2 + Docker
* **Managed**: Fly.io / Railway / Render
* **Frontend**: Vercel (Next.js)

---

## 📌 Roadmap

* [ ] Authentication (JWT)
* [ ] User accounts
* [ ] Categories & budgets
* [ ] Monthly reports
* [ ] Alembic migrations

---

## 📄 License

MIT License

---

## 👤 Author

Dehya Qalbi

---

If you have questions or want to extend this project, feel free to open an issue or PR 🚀
