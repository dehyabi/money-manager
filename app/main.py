from fastapi import FastAPI
from .database import engine, Base
from .routers import transactions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Money Manager API")

app.include_router(transactions.router)

@app.get("/")
def root():
    return {"status": "API is running 🚀"}
