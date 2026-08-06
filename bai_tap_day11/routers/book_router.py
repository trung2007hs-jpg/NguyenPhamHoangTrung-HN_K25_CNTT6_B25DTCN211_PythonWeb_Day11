from fastapi import APIRouter, Depends, HTTPException, status
from database import get_db
from sqlalchemy.orm import Session
from services.book_service import(
    get_all_books_service,
    get_book_by_id_service,
    create_book_service,
    update_book_service,
    delete_book_service,
    search_books_service,
    get_borrow_warning_service,
    get_top_borrowed_service
)
from schemas.book_schema import BookUpdate, BookCreate

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])

@router.get('/search')
def search_books(keyword: str, db: Session = Depends(get_db)):
    data = search_books_service(keyword, db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'No books match the keyword')
    return {
        'message': 'Tìm thấy sách khớp với từ khóa',
        'data': data
    }
    
@router.get('/borrow-warning', status_code=status.HTTP_200_OK)
def get_borrow_warning(threshold: int = 5, db: Session = Depends(get_db)):
    data = get_borrow_warning_service(threshold, db)
    if not data:
        return {
            "message": f"Không có sách nào cần cảnh báo (số lượng <= {threshold})",
            "data": None
        }
    return {
        "message": f"Danh sách sách cần cảnh báo (số lượng <= {threshold})",
        "data": data
    }
    
@router.get('/top-borrowed', status_code=status.HTTP_200_OK)
def get_top_borrowed(limit: int = 5, db: Session = Depends(get_db)):
    books = get_top_borrowed_service(limit, db)
    return {
        "message": f"Top {limit} cuốn sách được mượn nhiều nhất",
        "data": books
    }

@router.get('')
def get_all_books(db: Session = Depends(get_db)):
    data = get_all_books_service(db)
    return {
        'message': 'Lấy danh sách thành công',
        'data': data
    }
    
@router.get('/{id}')
def get_book_by_id(id, db: Session = Depends(get_db)):
    data = get_book_by_id_service(db, id)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Book Not Found')
    return {
        'message': 'Tìm thấy sách thành công',
        'data': data
    }
    
@router.post('', status_code=status.HTTP_201_CREATED)
def create_book(new_book: BookCreate, db: Session = Depends(get_db)):
    data = create_book_service(new_book, db)
    return {
        'message': 'Thêm sách thành công',
        'data': data
    }
    
@router.put('/{id}')
def update_book(id: int, update_book: BookUpdate, db: Session = Depends(get_db)):
    data = update_book_service(id, update_book, db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Book Not Found')
    return {
        'message': 'Cập nhật sách thành công',
        'data': data
    }
    
@router.delete('/{id}')
def delete_book(id: int, db: Session = Depends(get_db)):
    data = delete_book_service(id, db)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, 'Book Not Found')
    return {
        'message': 'Xóa sách thành công',
        'data': data
    }




