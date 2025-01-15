import pandas as pd
from BookFactory import BookFactory

class Librarian:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)

    def add_book(self, title, author, copies, genre, year):
        new_book = BookFactory.create_book(title, author, copies, genre, year)
        new_book_df = pd.DataFrame({
            'title': [new_book.title],
            'author': [new_book.author],
            'is_loaned': ['No'],  # Default value
            'copies': [new_book.copies],
            'genre': [new_book.genre],
            'year': [new_book.year],
            'available': [new_book.copies],  # Example logic for available copies
            'waiting_list': [str([])]  # Serialize list as string
        })

        # Ensure columns align correctly
        if set(new_book_df.columns) != set(self.df.columns):
            raise ValueError("Column mismatch between new_book and self.df")

        # Concatenate and save
        self.df = pd.concat([self.df, new_book_df], ignore_index=True)
        self.df.to_csv(self.csv_file, index=False)
        print("Book added successfully")

    def remove_book(self, title):
        # Check if the title exists in the 'title' column
        if title in self.df['title'].values:
            # Remove rows where the title matches
            self.df = self.df[self.df['title'] != title]
            # Save the updated DataFrame back to the CSV file
            self.df.to_csv(self.csv_file, index=False)
            print("Book removed successfully")
        else:
            print(f"Book with title '{title}' not found")


    def update_book(self, old_title, title=None, author=None, genre=None, year=None, copies=None):
        # Check if the book with the old title exists
        if old_title in self.df['title'].values:
            # Find the index of the row to update
            row_index = self.df[self.df['title'] == old_title].index[0]

            # Update the fields if new values are provided
            if title: self.df.at[row_index, 'title'] = title
            if author: self.df.at[row_index, 'author'] = author
            if genre: self.df.at[row_index, 'genre'] = genre
            if year: self.df.at[row_index, 'year'] = year
            if copies:
                self.df.at[row_index, 'copies'] = copies
                self.df.at[row_index, 'available'] = copies  # Update available copies as well

            # Save the updated DataFrame to the CSV file
            self.df.to_csv(self.csv_file, index=False)
            print(f"Book with title '{old_title}' has been updated.")
        else:
            print(f"Book with title '{old_title}' not found.")

    def check_availability(self, title):
        # Check if the book with the given title exists
        if title in self.df['title'].values:
            # Locate the row index of the book
            row_index = self.df[self.df['title'] == title].index[0]
            # Retrieve the number of available copies
            available = self.df.at[row_index, 'available']
            print(f"Book '{title}' has {available} copies available.")
        else:
            print(f"Book with title '{title}' not found.")


    def get_all_books(self):
        print(self.df[['title', 'author', 'is_loaned', 'copies', 'genre', 'year', 'available', 'waiting_list']])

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




