class Book:
    def __init__(self, title, author, is_loaned, copies, genre, year, available, waiting_list=None):
        self.title = title
        self.author = author
        self.is_loaned = is_loaned
        self.copies = copies
        self.genre = genre
        self.year = year
        self.available = available
        self.waiting_list = waiting_list

