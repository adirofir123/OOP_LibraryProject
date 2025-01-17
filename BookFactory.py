from Book import Book

class BookFactory:
    @staticmethod
    def create_book(title, author, copies, genre, year):
        return Book(title, author, copies, genre, year)


