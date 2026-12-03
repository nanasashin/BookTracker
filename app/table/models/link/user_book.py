from sqlmodel import SQLModel, JSON, Field
from typing import Optional

from ..utils import Date

class UserBookBase(SQLModel):
	finished: bool
	review: float
	bought_price: int
	acquired_from: str
	date_bought: Date | None = Field(sa_type=JSON)

class UserBookCreate(UserBookBase):
	user_id: int
	book_id: int

class UserBookPublic(UserBookBase):
	user_id: int
	book_id: int

class UserBookOptionalUpdate(SQLModel):
	finished: Optional[bool]
	review: Optional[float]
	bought_price: Optional[int]
	acquired_from: Optional[str]
	date_bought: Optional[Date]

	