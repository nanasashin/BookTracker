from pathlib import Path
from sqlmodel import SQLModel, create_engine

class Database:
    def __init__(self, path: Path):
        self.sqlite_url = f"sqlite:///{path}"
        self.engine = create_engine (
            self.sqlite_url, 
            connect_args={"check_same_thread": False}
        )

    def create_db_and_tables(self):
        SQLModel.metadata.create_all(self.engine)