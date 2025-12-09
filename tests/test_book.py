from src.models import Book


def test_borrow_and_return():
    book = Book(1, "Test", "Author", 2020, "123")
    assert book.borrow() == f"Книга {book.title} выдана"
    assert book.return_book() == "Книга успешно возвращена"
