from sqlmodel import Session
from table import Book

class BookCreate:
	pass

def create_book(engine , book: Book):
	with Session(engine) as session:
		session.add(book)
		session.commit()