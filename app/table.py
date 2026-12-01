from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

class BookSubgenreLink(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, 
        foreign_key="book.id", 
        primary_key=True
    )
    sub_genre_id: int | None = Field(
        default=None, 
        foreign_key="subgenre.id", 
        primary_key=True
    )

class BookAuthorLink(SQLModel, table=True):
    user_id: int | None = Field(
        default=None, 
        foreign_key="user.id", 
        primary_key=True
    )
    author_id: int | None = Field(
        default=None, 
        foreign_key="author.id", 
        primary_key=True
    )

class Subgenre(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str

class UserBookLink(SQLModel, table=True):
    user_id: int | None = Field(
        default=None,
        foreign_key="user.id", 
        primary_key=True
    )
    book_id: int | None = Field(
        default=None, 
        foreign_key="book.id", 
        primary_key=True
    )

class Author(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str

class Series(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str
    books: list["Book"] | None = Relationship(back_populates="series")

class Book(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    title: str
    genre: str
    sub_genre: list["Subgenre"] | None = Relationship()
    series: Optional[Series] = Relationship(back_populates="books")
    authors: list["Author"] = Relationship (
        back_populates="books",
        link_model=BookAuthorLink
    ) 

class User(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    books: list["Book"] = Relationship()