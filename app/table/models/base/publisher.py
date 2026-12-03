from sqlmodel import SQLModel, Field
from typing import Optional

class PublisherBase(SQLModel):
	name: str

class PublisherCreate(PublisherBase):
	pass

class PublisherPublic(PublisherBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class PublisherUpdate(PublisherBase):
	name: Optional[str]