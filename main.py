
from fastapi import FastAPI, Header
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class BookCreateModel(BaseModel):
    title: str
    author: str

@app.get('/books')
def get_name() -> list[dict]:
    return books.books


@app.get('/greet')
async def greet_name(name:Optional[str] = "User", age: int = 0):
    return {"message": f"Hello, {name}! You are {age} years old."}

@app.post('/create_book')
async def create_book(book_data:BookCreateModel):
    return {
        "title": book_data.title,
        "author": book_data.author
    }

@app.get('/get_header')
async def get_headers(
    accept:str = Header(None)
):
    pass
    