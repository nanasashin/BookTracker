from app.table.tables import Book

from pathlib import Path
from typing import Annotated
from contextlib import asynccontextmanager

from db import Database
from config import get_config

from sqlmodel import Session

from fastapi import FastAPI, Depends
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = Path(__file__).resolve().parent.parent

cfg = get_config(BASE_DIR / "conf.toml")
db = Database(BASE_DIR / cfg["database"]["host"])

@asynccontextmanager
async def lifespan(app: FastAPI):
    db.create_db_and_tables()
    yield

def get_session():
    with Session(db.engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return RedirectResponse(url=cfg["path"]["book"])

@app.get("/external/jquery")
async def jquery():
    return FileResponse(BASE_DIR / cfg["import"]["jquery"])

@app.get("/book")
def root():
	pass

@app.post("/book")
def create_book(book: Book, session: SessionDep):
    session.add(book)
    session.commit()
    session.refresh()
    return book

app.mount(cfg["path"]["book"], StaticFiles(directory=BASE_DIR / cfg["mount"]["book"], html=True), name="static")
