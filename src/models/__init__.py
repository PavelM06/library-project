# src/models/__init__.py

from .book import Book
from .user import User
from .library import Library  # ← ЭТА СТРОКА ОТСУТСТВОВАЛА!

__all__ = ["Book", "User", "Library"]  # ← Убедитесь, что Library здесь тоже есть
