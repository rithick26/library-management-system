from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.book import Book


# -----------------------------
# CREATE BOOK
# -----------------------------
def create_book(db: Session, title: str, author: str, year: int, category:str):
    # Check duplicate
    existing_book = db.query(Book).filter(
        Book.title == title,
        Book.author == author
    ).first()

    if existing_book:
        return None  # handled in service layer

    new_book = Book(
        title=title,
        author=author,
        year=year,
        category=category
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


# -----------------------------
# GET ALL BOOKS (with filters)
# -----------------------------
def get_books(
    db: Session,
    author: str = None,
    available: bool = None,
    q: str = None,
    limit: int = 10,
    offset: int = 0,
):
    query = db.query(Book)

    # Filter by author
    if author:
        query = query.filter(Book.author.ilike(f"%{author}%"))

    # Filter by availability
    if available is not None:
        query = query.filter(Book.available == available)

    # Search (title OR author)
    if q:
        query = query.filter(
            or_(
                Book.title.ilike(f"%{q}%"),
                Book.author.ilike(f"%{q}%")
            )
        )

    return query.offset(offset).limit(limit).all()


# -----------------------------
# GET BOOK BY ID
# -----------------------------
def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


# -----------------------------
# UPDATE BOOK
# -----------------------------
def update_book(db: Session, book: Book, update_data: dict):
    for key, value in update_data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)

    return book


# -----------------------------
# DELETE BOOK
# -----------------------------
def delete_book(db: Session, book: Book):
    db.delete(book)
    db.commit()
    return True


# -----------------------------
# BORROW BOOK
# -----------------------------
def borrow_book(db: Session, book: Book):
    if not book.available:
        return None  # already borrowed

    book.available = False
    db.commit()
    db.refresh(book)

    return book


# -----------------------------
# RETURN BOOK
# -----------------------------
def return_book(db: Session, book: Book):
    if book.available:
        return None  # already available

    book.available = True
    db.commit()
    db.refresh(book)

    return book