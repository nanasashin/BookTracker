from sqlmodel import SQLModel, Field
from typing import Optional

class SeriesBase(SQLModel):
	name: str

class SeriesCreate(SeriesBase):
	pass

class SeriesPublic(SeriesBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class SeriesUpdate(SeriesBase):
	name: Optional[str]