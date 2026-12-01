from sqlmodel import SQLModel, Field, Relationship, JSON
from typing import Optional

class Date(SQLModel):
    year: int
    month: int
    date: int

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

class BookTropeLink(SQLModel, table=True):
    book_id: int | None = Field(
        default=None, 
        foreign_key="book.id", 
        primary_key=True
    )
    trope_id: int | None = Field(
        default=None, 
        foreign_key="trope.id", 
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
    books: list["Book"] | None = Relationship(back_populates="series")

class Book(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    title: str
    genre: str
    format: str
    book_order: int
    page_count: int
    cover_url: str

    users: list["User"] | None = Relationship (
        back_populates="books",
        link_model=UserBookLink
    )
    series: Optional["Series"] = Relationship (back_populates="books")
    publisher: Optional["Publisher"] = Relationship (back_populates="books")
    format: Optional["Format"] = Relationship (back_populates="books")
    sub_genre: list["Subgenre"] | None = Relationship (
        back_populates="books",
        link_model=BookSubgenreLink
    )
    trope: list["Trope"] | None = Relationship (
        back_populates="books",
        link_model=BookTropeLink
    )    
    authors: list["Author"] = Relationship (
        back_populates="books",
        link_model=BookAuthorLink
    )
    
class User(SQLModel, table=True):
    id: int | None = Field(
        default=None, 
        primary_key=True
    )
    books: list["Book"] | None = Relationship(
        back_populates="users",
        link_model=UserBookLink
    )