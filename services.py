from models import Book
from sqlalchemy.orm import Session
from schemas import BookCreate, BookPostResponse, BookGetResponse

def create_book(db: Session, data: BookCreate):
    book_instance = Book(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return BookPostResponse.model_validate(book_instance)

def get_books(db: Session):
    books = db.query(Book).all()
    return [BookGetResponse.model_validate(book) for book in books]

def get_book_id(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    if book:
        return BookGetResponse.model_validate(book)
    return None

def update_book(db: Session, book: BookCreate, book_id: int):
    book_instance = db.query(Book).filter(Book.id == book_id).first()
    if book_instance:
        for key, value in book.model_dump().items():
            setattr(book_instance, key, value)
        db.commit()
        db.refresh(book_instance)
        return BookGetResponse.model_validate(book_instance)
    return None

def delete_book(db: Session, id: int):
    book_instance = db.query(Book).filter(Book.id == id).first()
    if book_instance:
        db.delete(book_instance)
        db.commit()
        return BookGetResponse.model_validate(book_instance)
    return None
