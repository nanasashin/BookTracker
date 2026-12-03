from sqlmodel import Session
from app.table.base import Book

class BookCreate:
	pass

def create_book(engine , book: Book):
	with Session(engine) as session:
		session.add(book)
		session.commit()