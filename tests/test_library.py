from src.models import Book, User, Library


def test_add_book():
    lib = Library()
    book = Book(1, "1984", "Orwell", 1949, "978-0-452-28423-4")
    lib.add_book(book)
    assert lib.get_book(1) == book


def test_add_user():
    lib = Library()
    user = User("Alice", "Smith", 101)
    lib.add_user(user)
    assert lib.get_user(101) == user
