from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.schemas.book_schema import BookCreate, BookUpdate, BookResponse
from app.services import book_service

router = APIRouter()


# -----------------------------
# CREATE BOOK
# -----------------------------
@router.post("/", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book_service(db, book)


# -----------------------------
# GET ALL BOOKS (FILTER + SEARCH + PAGINATION)
# -----------------------------
@router.get("/", response_model=List[BookResponse])
def get_books(
    author: Optional[str] = Query(None),
    available: Optional[bool] = Query(None),
    q: Optional[str] = Query(None),
    limit: int = Query(10, ge=1),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    return book_service.get_books_service(
        db,
        author=author,
        available=available,
        q=q,
        limit=limit,
        offset=offset
    )


# -----------------------------
# GET BOOK BY ID
# -----------------------------
@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.get_book_service(db, book_id)


# -----------------------------
# UPDATE BOOK
# -----------------------------
@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    book_update: BookUpdate,
    db: Session = Depends(get_db)
):
    return book_service.update_book_service(db, book_id, book_update)


# -----------------------------
# DELETE BOOK
# -----------------------------
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.delete_book_service(db, book_id)


# -----------------------------
# BORROW BOOK
# -----------------------------
@router.post("/{book_id}/borrow", response_model=BookResponse)
def borrow_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.borrow_book_service(db, book_id)


# -----------------------------
# RETURN BOOK
# -----------------------------
@router.post("/{book_id}/return", response_model=BookResponse)
def return_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.return_book_service(db, book_id)