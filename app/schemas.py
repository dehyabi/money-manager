from pydantic import BaseModel
from datetime import datetime

class TransactionCreate(BaseModel):
    type: str
    category: str
    amount: float
    description: str | None = None

class TransactionResponse(TransactionCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
