from .book import Book


class Library:
    def __init__(self):
        self.__books = {}  # key: book_id
        self.__users = {}  # key: user.id

    def add_book(self, book):
        if book.book_id in self.__books:
            raise ValueError(f"Книга с ID {book.book_id} уже существует")
        self.__books[book.book_id] = book

    def add_user(self, user):
        if user.id in self.__users:
            raise ValueError(f"Пользователь с ID {user.id} уже существует")
        self.__users[user.id] = user

    def get_book(self, book_id):
        return self.__books.get(book_id)

    def get_user(self, user_id):
        return self.__users.get(user_id)
