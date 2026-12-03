from sqlmodel import SQLModel, Field, JSON

from table.models.link.user_book import UserBookBase

class BookSubgenre(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id",
    )
    sub_genre_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="subgenre.id", 
    )

class BookTrope(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id",
    )
    trope_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="trope.id", 
    )

class BookAuthor(SQLModel, table=True):
    user_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="user.id", 
    )
    author_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="author.id", 
    )

class UserBook(UserBookBase, table=True):
    user_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="user.id", 
    )
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id", 
    )