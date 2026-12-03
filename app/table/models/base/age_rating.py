from sqlmodel import SQLModel, Field
from typing import Optional

class AgeRatingBase(SQLModel):
	rating: str
	starting_age: int
	ending_age: int

class AgeRatingCreate(AgeRatingBase):
	pass

class AgeRatingPublic(AgeRatingBase):
	id: int

class AgeRatingUpdate(AgeRatingBase):
	rating: Optional[str]
	starting_age: Optional[int]
	ending_age: Optional[int]