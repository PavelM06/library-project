from src.models import User


def test_user_creation():
    user = User("Alice", "Smith", 101)
    assert user.id == 101
    assert user.name == "Alice"
