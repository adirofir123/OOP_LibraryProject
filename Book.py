class Book:
    def __init__(self, title, author, is_loaned, copies, genre, year):
        self.title = title
        self.author = author
        self.is_loaned = is_loaned
        self.copies = copies
        self.genre = genre
        self.year = year

    def loan(self):
        if self.is_loaned:
            return f"Book '{self.title}' is already loaned out."
        if self.copies > 0:
            self.is_loaned = True
            self.copies -= 1
            return f"Book '{self.title}' has been successfully loaned."
        else:
            return f"Book '{self.title}' is out of stock."

    def return_book(self):
        if not self.is_loaned:
            return f"Book '{self.title}' is not currently loaned."
        self.is_loaned = False
        self.copies += 1
        return f"Book '{self.title}' has been successfully returned."