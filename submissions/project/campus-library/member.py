
class Member:
    def __init__(self, name, max_books=2):
        self.name = name
        self.max_books = max_books
        self._books = []

    @property
    def books(self):
        return self._books

    def can_borrow(self):
        return len(self._books) < self.max_books

    def record(self, item):
        self._books.append(item)
