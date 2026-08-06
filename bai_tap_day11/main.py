from fastapi import FastAPI
from database import Base, engine
from models.book_model import Book
from routers.book_router import router

Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(router)