from sqlmodel import Field, Relationship
from typing import Optional

from table.models.base.book import BookBase
from table.models.base.user import UserBase
from table.models.base.trope import TropeBase
from table.models.base.sub_genre import SubGenreBase
from table.models.base.series import SeriesBase
from table.models.base.publisher import PublisherBase
from table.models.base.format import FormatBase
from table.models.base.author import AuthorBase
from table.models.base.age_rating import AgeRatingBase

from table.link import *

class Format(FormatBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="format",
    )

class Publisher(PublisherBase, table=True):
    id: int | None = Field (
        default=None, 
        primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="publisher"
    )

class AgeRating(AgeRatingBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )

class SubGenre(SubGenreBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="sub_genre", link_model=BookSubgenre
    )

class Trope(TropeBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="trope", link_model=BookTrope
    )

class Author(AuthorBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="authors", link_model=BookAuthor
    )

class Series(SeriesBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="series"
    )

class Book (BookBase, table=True):
    id: int | None = Field (
        default=None, primary_key=True
    )
    users: list["User"] | None = Relationship (
        back_populates="books", link_model=UserBook
    )
    sub_genre: list["SubGenre"] | None = Relationship (
        back_populates="books", link_model=BookSubgenre
    )
    trope: list["Trope"] | None = Relationship (
        back_populates="books", link_model=BookTrope
    )    
    authors: list["Author"] = Relationship (
        back_populates="books", link_model=BookAuthor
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
    
class User(UserBase, table=True):
    id: int | None = Field(
        default=None, primary_key=True
    )
    books: list["Book"] | None = Relationship (
        back_populates="users", link_model=UserBook
    )