from pydantic import BaseModel
from fastapi import APIRouter, FastAPI, status
from fastapi.exceptions import HTTPException


books = [
    {   "id": 1,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "year": 1925
    },
    {   "id": 2,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee", 
        "year": 1960
    },
    {   "id": 3,
        "title": "1984",
        "author": "George Orwell",
        "year": 1949
    },
    {   "id": 4,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "year": 1813
    }
]

router = APIRouter()

@router.get("/books")
def get_books():
    return books

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

@router.post("/books")
def create_book(book: Book):
    books.append(book.dict())
    return status.HTTP_201_CREATED, {"message": f"Book '{book.title}' has been created."}

@router.get("/book/{book_id}")
def get_book(book_id: int): 
    v = [book for book in books if book["id"] == book_id]
    if v:
        return v[0]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")

@router.put("/book/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books[index] = updated_book.dict()
            return status.HTTP_200_OK, {"message": f"Book '{updated_book.title}' has been updated."}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")

@router.delete("/book/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            deleted_book = books.pop(index)
            return status.HTTP_200_OK, {"message": f"Book '{deleted_book['title']}' has been deleted."}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")