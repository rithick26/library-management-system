from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.schemas.book_schema import BookCreate, BookUpdate
from app.crud import book_crud


# -----------------------------
# CREATE BOOK
# -----------------------------
def create_book_service(db: Session, book_data: BookCreate):
    new_book = book_crud.create_book(
        db,
        title=book_data.title,
        author=book_data.author,
        year=book_data.year,
        category=book_data.category 
    )

    if not new_book:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Book with same title and author already exists"
        )

    return new_book


# -----------------------------
# GET ALL BOOKS
# -----------------------------
def get_books_service(
    db: Session,
    author: str = None,
    available: bool = None,
    q: str = None,
    limit: int = 10,
    offset: int = 0,
):
    return book_crud.get_books(db, author, available, q, limit, offset)


# -----------------------------
# GET BOOK BY ID
# -----------------------------
def get_book_service(db: Session, book_id: int):
    book = book_crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return book


# -----------------------------
# UPDATE BOOK
# -----------------------------
def update_book_service(db: Session, book_id: int, update_data: BookUpdate):
    book = book_crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    updated_book = book_crud.update_book(
        db,
        book,
        update_data.dict(exclude_unset=True)
    )

    return updated_book


# -----------------------------
# DELETE BOOK
# -----------------------------
def delete_book_service(db: Session, book_id: int):
    book = book_crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    book_crud.delete_book(db, book)

    return {"message": "Book deleted successfully"}


# -----------------------------
# BORROW BOOK
# -----------------------------
def borrow_book_service(db: Session, book_id: int):
    book = book_crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    updated_book = book_crud.borrow_book(db, book)

    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Book is already borrowed"
        )

    return updated_book


# -----------------------------
# RETURN BOOK
# -----------------------------
def return_book_service(db: Session, book_id: int):
    book = book_crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    updated_book = book_crud.return_book(db, book)

    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Book is already available"
        )

    return updated_book