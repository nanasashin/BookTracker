from sqlmodel import SQLModel, Field
from typing import Optional

class TropeBase(SQLModel):
	name: str

class TropeCreate(TropeBase):
	pass

class TropePublic(TropeBase):
	id: Optional[int] = Field(default=None, primary_key=True)

class TropeUpdate(TropeBase):
	name: Optional[str]