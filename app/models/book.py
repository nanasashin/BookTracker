from sqlmodel import SQLModel, Field
from typing import Optional

class BookBase(SQLModel):
	title: str
	genre: str
	format: str
	book_order: int
	page_count: int
	cover_url: str

class BookCreate(BookBase):
	pass

class BookPublic(BookBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class BookUpdate(SQLModel):
	title: Optional[str]
	genre: Optional[str]
	format: Optional[str]
	book_order: Optional[int]
	page_count: Optional[int]
	cover_url: Optional[str]



