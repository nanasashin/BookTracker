from fastapi import APIRouter
from table import Book

router = APIRouter(
	prefix="/book",
	tags=["users"]
)


