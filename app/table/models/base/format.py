from sqlmodel import SQLModel, Field
from typing import Optional

class FormatBase(SQLModel):
	name: str

class FormatCreate(FormatBase):
	pass

class FormatPublic(FormatBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class FormatUpdate(FormatBase):
	name: Optional[str]