import json

from Book import Book

class FileManager:
    @staticmethod
    def save_books(books, filename):
        with open(filename, 'w') as file:
            json.dump([book.__dict__ for book in books], file)

    @staticmethod
    def load_books(filename):
        with open(filename, 'r') as file:
            book_data = json.load(file)
        return [Book(**data) for data in book_data]
