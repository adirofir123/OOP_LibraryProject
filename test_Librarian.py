from unittest import TestCase

from Librarian import Librarian


class TestLibrarian(TestCase):
    def test_add_book(self):
        librarian = Librarian('books.csv')
        librarian.add_book('benjamin', 'benjamin', 3, 'benjamin', 3)
        exists = 'benjamin' in librarian.df["title"].values
        assert exists


