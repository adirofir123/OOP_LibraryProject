class Book:
    def __init__(self, title, author, is_loaned, copies, genre, year):
        self.title = title
        self.author = author
        self.is_loaned = is_loaned
        self.copies = copies
        self.genre = genre
        self.year = year
        self.available = self.check_availability
        self.waiting_list = [[]]


    def check_availability(self):
        if self.is_loaned == 'Yes':
            self.available = 0
        else:
            self.available = self.copies