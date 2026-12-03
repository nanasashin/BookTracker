from sqlmodel import SQLModel

class Date(SQLModel):
    year: int
    month: int
    date: int