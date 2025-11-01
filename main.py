from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import BookCreate, BaseResponse
from services import create_book, get_books, get_book_id, update_book, delete_book
from db import get_db  # This should provide db session

app = FastAPI()

@app.post("/books", response_model=BaseResponse)
def create_book_api(book: BookCreate, db: Session = Depends(get_db)):
    result = create_book(db, book)
    return BaseResponse(
        status=201,
        message="Book created successfully.",
        data=result,
        error=None
    )

@app.get("/books", response_model=BaseResponse)
def get_books_api(db: Session = Depends(get_db)):
    result = get_books(db)
    return BaseResponse(
        status=200,
        message="Books fetched successfully",
        data=result,
        error=None
    )

@app.get("/books/{book_id}", response_model=BaseResponse)
def get_book_api(book_id: int, db: Session = Depends(get_db)):
    result = get_book_id(db, book_id)
    if not result:
        return BaseResponse(status=404, message="Book not found", data=None, error=None)
    return BaseResponse(
        status=200,
        message="Book retrieved",
        data=result,
        error=None
    )

@app.put("/books/{book_id}", response_model=BaseResponse)
def update_book_api(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    result = update_book(db, book, book_id)
    if not result:
        return BaseResponse(status=404, message="Book not found", data=None, error=None)
    return BaseResponse(
        status=200,
        message="Book updated successfully",
        data=result,
        error=None
    )

@app.delete("/books/{book_id}", response_model=BaseResponse)
def delete_book_api(book_id: int, db: Session = Depends(get_db)):
    result = delete_book(db, book_id)
    if not result:
        return BaseResponse(status=404, message="Book not found", data=None, error=None)
    return BaseResponse(
        status=200,
        message="Book deleted successfully",
        data=result,
        error=None
    )
