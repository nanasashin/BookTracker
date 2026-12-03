from fastapi import APIRouter
from app.table.tables import Book

router = APIRouter(
	prefix="/book",
	tags=["users"]
)


