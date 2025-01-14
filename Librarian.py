import pandas as pd

class Librarian:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)


    def add_book(self):
        pass

    def remove_book(self):
       pass

    def update_book(self):
        pass

    def check_availability(self):
        pass

    def get_all_books(self):
        pass

    def lend_book(self):
        pass

    def return_book(self):
        pass

    def search_book(self):
        pass

    def add_to_waiting_list(self):
        pass

    def remove_from_waiting_list(self):
        pass

    def logout(self):
        pass




