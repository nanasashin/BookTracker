from sqlmodel import SQLModel, Field
from typing import Optional

class AuthorBase(SQLModel):
	name: str

class AuthorCreate(AuthorBase):
	pass

class AuthorPublic(AuthorBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class AuthorUpdate(AuthorBase):
	name: Optional[str]