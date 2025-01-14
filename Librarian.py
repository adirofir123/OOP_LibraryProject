import pandas as pd

class Librarian:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)
        self.df.set_index('title', inplace=True)

    def add_book(self, title, author, genre, year, copies):
        new_book = pd.DataFrame({
            'title': [title],
            'author': [author],
            'genre': [genre],
            'year': [year],
            'available': [copies],
            'waiting_list': [[]]
        })
        self.df = pd.concat([self.df, new_book], ignore_index=True)
        self.df.to_csv(self.csv_file, index=False)
        print("Book added successfully")

    def remove_book(self, title):
        if title in self.df.index:
            self.df = self.df.drop(title)
            self.df.to_csv(self.csv_file, index=False)
            print("Book removed successfully")
        else:
            print(f"Book with title {title} not found")

    def update_book(self, title=None, author=None, genre=None, year=None, copies=None):
        if title in self.df.index:
            if title: self.df.at[title ,'title'] = title
            if author: self.df.at[title, 'author'] = author
            if genre: self.df.at[title, 'genre'] = genre
            if year: self.df.at[title, 'year'] = year
            if copies: self.df.at[title, 'copies'] = copies
            self.df.to_csv(self.csv_file, index=False)
            print(f"Book with title {title} has been updated.")
        else:
            print(f"Book with title {title} not found.")

    def check_availability(self, title):
        if title in self.df.index:
            available = self.df.at[title, 'available']
            print(f"Book '{self.df.at[title, 'title']}' has {available} copies available.")
        else:
            print(f"Book with ID {title} not found.")

    def get_all_books(self):
        print(self.df[['title', 'author', 'genre', 'year', 'copies', 'available', 'waiting_list']])

    def lend_book(self, title, name, id):
        if title in self.df.index:
            if self.df.at[title, 'available'] > 0:
                self.df.at[title, 'available'] -= 1
                if self.df.at[title, 'available'] == 0:
                    self.df.at[title, 'is_loaned'] = 'Yes'
                print(f"Book '{self.df.at[title, 'title']}' has been lent")
                self.df.to_csv(self.csv_file, index=False)
            else:
                print(f"Book '{self.df.at[title, 'title']}' is not available. Adding client to waiting list.")
                self.add_to_waiting_list(title, name, id)
        else:
            print(f"Book with ID {title} not found.")


    def return_book(self, title):
        if title in self.df.index:
            self.df.at[title, 'available'] += 1
            if self.df.at[title, 'is_loaned'] == 'Yes':
                self.df.at[title, 'is_loaned'] = 'No'
            print(f"Book '{self.df.at[title, 'title']}' has been returned")
            self.df.to_csv(self.csv_file, index=False)
            self.notify_user(title)#TO DOOOO
        else:
            print(f"Book with ID {title} not found.")

    def search_book(self, query, search_type):
        query = query.lower()
        if search_type == 'title':
            results = self.df[self.df['title'].str.contains(query, case=False, na=False)]
        elif search_type == 'author':
            results = self.df[self.df['author'].str.contains(query, case=False, na=False)]
        elif search_type == 'genre':
            results = self.df[self.df['genre'].str.contains(query, case=False, na=False)]
        elif search_type == 'year':
            results = self.df[self.df['year'].astype(str).str.contains(query, case=False, na=False)]
        else:
            results = pd.DataFrame()

        if results.empty:
            print(f"No books found for '{query}' in {search_type}.")
        else:
            print(results[['title', 'author', 'genre', 'year', 'available']])

    def add_to_waiting_list(self, title, name, id):
        if title in self.df.index:
            waiting_list = self.df.at[title, 'waiting_list']
            waiting_list.append({name,id})

            self.df.at[title, 'waiting_list'] = waiting_list
            self.df.to_csv(self.csv_file, index=False)
            print(f"User '{name}' added to waiting list for '{self.df.at[title, 'title']}'.")
        else:
            print(f"Book with ID {title} not found.")

    def remove_from_waiting_list(self, title, name):
        if title in self.df.index:
            waiting_list = self.df.at[title, 'waiting_list']
            if name in waiting_list:
                waiting_list.remove(name)
                self.df.at[title, 'waiting_list'] = waiting_list
                self.df.to_csv(self.csv_file, index=False)
                print(f"'{name}' removed from waiting list for '{self.df.at[title, 'title']}'.")
            else:
                print(f"'{name}' is not in the waiting list for '{self.df.at[title, 'title']}'.")
        else:
            print(f"Book with title {title} not found.")


    def notify_user(self, title):
        if title in self.df.index:
            waiting_list = self.df.at[title, 'waiting_list']
            for name in waiting_list:
                pass


    def logout(self):
        pass




