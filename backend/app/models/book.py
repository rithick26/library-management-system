from sqlalchemy import Column, Integer, String, Boolean, UniqueConstraint, Index
from app.database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    category = Column(String, nullable=False, default="General")
    
    available = Column(Boolean, default=True)

    # Prevent duplicate books (same title + author)
    __table_args__ = (
        UniqueConstraint("title", "author", name="unique_book_title_author"),
        Index("idx_author", "author"),
    )

    def __repr__(self):
        return f"<Book(title='{self.title}', author='{self.author}', year={self.year})>"