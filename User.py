class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def borrow_book(self, book):
        if 'borrow' not in self:
            print(f"User '{self.username}' does not have permission to borrow books.")
            return
        result = book.loan()
        print(f"'{book.title}' has been successfully borrowed by {self.username}." if result.startswith("Book") else result)

    def return_book(self, book):
        if 'borrow' not in self.permissions:
            print(f"User '{self.username}' does not have permission to return books.")
            return
        result = book.return_book()
        print(f"'{book.title}' has been returned by {self.username}." if result.startswith("Book") else result)
