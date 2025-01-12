from BookSearcher import BookSearcher
from WaitingList import WaitingList


class Librarian:
    def __init__(self):
        self.books = []
        self.users = []
        self.waiting_list = WaitingList()

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        self.books = [b for b in self.books if b != book]

    @staticmethod
    def update_book(book, title=None, author=None, genre=None, year=None):
        if title:
            book.title = title
        if author:
            book.author = author
        if genre:
            book.genre = genre
        if year:
            book.year = year

    def loan_book(self, book, user):
        if not self.check_user_permission(user, "borrow"):
            print(f"User '{user.username}' does not have permission to borrow books.")
            return

        if book.is_loaned:
            print(f"'{book.title}' is already loaned out.")
            self.waiting_list.add_to_waitlist(user, book)
        else:
            print(f"'{book.title}' has been loaned to {user.username}.")
            book.loan()

    def return_book(self, book, user):
        if not self.check_user_permission(user, "borrow"):
            print(f"User '{user.username}' does not have permission to return books.")
            return

        book.return_book()
        print(f"'{book.title}' has been returned by {user.username}.")

        self.waiting_list.notify_user()

    def check_user_permission(self, user, action):
        return action in user.permissions

    def search_books(self, query, search_type="name"):
        searcher = BookSearcher()
        return searcher.search(self.books, query, search_type)
