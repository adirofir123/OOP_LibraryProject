class Book:
    def __init__(self, title, author, copies, genre, year):
        self.title = title
        self.author = author
        self.is_loaned = 'No'
        self.copies = copies
        self.genre = genre
        self.year = year
        self.available = copies
        self.waiting_list = [str([])]

