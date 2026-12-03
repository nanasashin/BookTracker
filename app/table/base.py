from sqlmodel import SQLModel, Field, Relationship, JSON
from typing import Optional

from models.book import BookBase
from models.utils import Date

class BookSubgenreLink(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id"
    )
    sub_genre_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="subgenre.id" 
    )

class BookTropeLink(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id"
    )
    trope_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="trope.id", 
    )

class BookAuthorLink(SQLModel, table=True):
    user_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="user.id", 
    )
    author_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="author.id", 
    )

class UserBookLink(SQLModel, table=True):
    user_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="user.id", 
    )
    book_id: int | None = Field(
        default=None, primary_key=True,
        foreign_key="book.id", 
    )
    finished: bool
    review: float
    bought_price: int
    acquired_from: str
    date_bought: Date | None = Field(sa_type=JSON)

class Format:
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str
    books: list["Book"] | None = Relationship (
        back_populates="format",
    )

class Publisher(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str

    books: list["Book"] | None = Relationship (back_populates="publisher")

class AgeRating(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    rating: str
    starting_age: int
    ending_age: int

class Subgenre(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str

    books: list["Book"] | None = Relationship(
        back_populates="sub_genre",
        link_model=BookSubgenreLink
    )

class Trope(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    name: str

    books: list["Book"] | None = Relationship(
        back_populates="trope"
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
    books: list["Book"] | None = Relationship(
        back_populates="series"
    )

class Book (BookBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    users: list["User"] | None = Relationship (
        back_populates="books", link_model=UserBookLink
    )
    sub_genre: list["Subgenre"] | None = Relationship (
        back_populates="books", link_model=BookSubgenreLink
    )
    trope: list["Trope"] | None = Relationship (
        back_populates="books", link_model=BookTropeLink
    )    
    authors: list["Author"] = Relationship (
        back_populates="books", link_model=BookAuthorLink
    )
    series: Optional["Series"] = Relationship (
        back_populates="books"
    )
    publisher: Optional["Publisher"] = Relationship (
        back_populates="books"
    )
    format: Optional["Format"] = Relationship (
        back_populates="books"
    )
    
class User(SQLModel, table=True):
    id: int | None = Field(
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship(
        back_populates="users", link_model=UserBookLink
    )