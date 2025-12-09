class User:
    '''Допустим здесь изменения в проекте от второго человека'''
    def __init__(self, name: str, surname: str, id: int):
        self.name = name
        self.surname = surname
        self.id = id
        self.borrowed_books = []

    @property
    def books(self):
        return self.borrowed_books
