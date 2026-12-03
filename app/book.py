from fastapi import APIRouter
from table.base import Book

router = APIRouter(
	prefix="/book",
	tags=["users"]
)


