class Book:
    def __init__(self, title, author, is_loaned, copies, genre, year, available):
        self.title = title
        self.author = author
        self.is_loaned = is_loaned
        self.copies = copies
        self.genre = genre
        self.year = year
        self.available = available

    def loan(self):
        if self.is_loaned == "Yes":
            return f"Book '{self.title}' is already loaned out."
        else:
            self.available -= 1
            if self.available == 0:
                self.is_loaned = "Yes"
            return f"Book '{self.title}' has been successfully loaned."

    def return_book(self):
        if not self.is_loaned:
            return f"Book '{self.title}' is not currently loaned."
        self.is_loaned = False
        self.copies += 1
        return f"Book '{self.title}' has been successfully returned."