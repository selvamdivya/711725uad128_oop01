
from item import Item


class EBook(Item):
    def __init__(self, title, author, size):
        super().__init__(title, author)
        self.size = size
        self._available = True

    def borrow(self):
        if self._available:
            self._available = False
            return True
        return False

    def give_back(self):
        self._available = True

    def describe(self):
        return f"{self.title} by {self.author} ({self.size} MB)"

    def loan_days(self):
        return 7

    def __repr__(self):
        return f"EBook({self.title!r}, {self.author!r}, {self.size})"
