from sqlmodel import SQLModel, Field
from typing import Optional

class SubGenreBase(SQLModel):
	name: str

class SubGenreCreate(SubGenreBase):
	pass

class SubGenrePublic(SubGenreBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class SubGenreUpdate(SubGenreBase):
	name: Optional[str]