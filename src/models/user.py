class User:
    '''Допустим здесь изменения от первого пользователя(главного)'''
    def __init__(self, name: str, surname: str, id: int):
        self.name = name
        self.surname = surname
        self.id = id
        self.borrowed_books = []

    @property
    def books(self):
        return self.borrowed_books
