from Book import Book

class BookFactory:
    @staticmethod
    def create_book(title, author, is_loaned, copies, genre, year , available):
        return Book(title, author, is_loaned, copies, genre, year , available)


