from sqlalchemy.orm import Session
from models.book_model import Book
from schemas.book_schema import BookUpdate, BookCreate
from sqlalchemy import or_

def get_all_books_service(db: Session):
    list_books = db.query(Book).all()
    return list_books

def get_book_by_id_service(db: Session, id: int):
    book = db.query(Book).filter(id == Book.id).first()
    if book is None:
        return
    return book

def create_book_service(new_book: BookCreate, db: Session):
    book = Book(**new_book.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def update_book_service(id: int, update_book: BookUpdate, db: Session):
    book = db.query(Book).filter(id == Book.id).first()
    if book is None:
        return
    for key, value in update_book.model_dump(exclude_unset=True).items():
        setattr(book, key, value)
    db.commit()
    db.refresh(book)
    return book

def delete_book_service(id: int, db: Session):
    book = db.query(Book).filter(id == Book.id).first()
    if book is None:
        return
    db.delete(book)
    db.commit()
    return book

def search_books_service(keyword: str, db: Session):
    find_book = db.query(Book).filter(
        or_(
            Book.title.ilike(f'%{keyword}%'),
            Book.author.ilike(f'%{keyword}%'),
            Book.category.ilike(f'%{keyword}%')
        )
    ).all()
    if not find_book:
        return
    return find_book

def get_borrow_warning_service(threshold: int, db: Session):
    books_warning = db.query(Book).filter(Book.available_quantity <= threshold).all()
    if not books_warning:
        return
    return books_warning

def get_top_borrowed_service(limit: int, db: Session):
    books = db.query(Book).order_by(Book.borrow_count.desc()).limit(limit).all()
    if not books:
        return None
    return books