from sqlmodel import SQLModel, Field
from typing import Optional

class UserBase(SQLModel):
	name: str

class UserCreate(UserBase):
	pass

class UserPublic(UserBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class UserUpdate(UserBase):
	name: Optional[str]