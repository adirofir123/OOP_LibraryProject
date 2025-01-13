import pandas as pd
from BookSearcher import BookSearcher
from WaitingList import WaitingList


class Librarian:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)  # Read books data from the CSV
        self.waiting_list = WaitingList()

    def _update_is_loaned_and_available(self):
        """Private helper to update the 'is_loaned' and 'available' fields."""
        self.df['is_loaned'] = self.df['copies'].apply(lambda x: 'Yes' if x == 0 else 'No')
        self.df['available'] = self.df['copies'] - self.df['loaned']  # Assuming 'loaned' field tracks loaned books

    def add_book(self, title, author, genre, year, copies):# dont i need to receive here a book object??? and then book.title etc. TO DO
        # Create a new book as a DataFrame
        new_book = pd.DataFrame({
            'title': [title],
            'author': [author],
            'is_loaned': ['No' if copies > 0 else 'Yes'],  # Initially set to 'No' if copies > 0
            'copies': [copies],
            'genre': [genre],
            'year': [year],
            'available': [copies],
            'loaned': [0]  # Assume no books are loaned initially
        })

        # Append the new book to the existing DataFrame
        self.df = pd.concat([self.df, new_book], ignore_index=True)

        # Save the updated DataFrame back to the CSV file
        self.df.to_csv(self.csv_file, index=False)

    def remove_book(self, book_title): #TO DO
        """Remove a book by title."""
        self.df = self.df[self.df['title'] != book_title]
        self._update_is_loaned_and_available()
        self.df.to_csv(self.csv_file, index=False)

    def update_book(self, title, new_title=None, new_author=None, new_genre=None, new_year=None, new_copies=None): # TO DO
        """Update a book's details."""
        book_index = self.df[self.df['title'] == title].index

        if not book_index.empty:
            # Update book details if provided
            if new_title:
                self.df.at[book_index[0], 'title'] = new_title
            if new_author:
                self.df.at[book_index[0], 'author'] = new_author
            if new_genre:
                self.df.at[book_index[0], 'genre'] = new_genre
            if new_year:
                self.df.at[book_index[0], 'year'] = new_year
            if new_copies is not None:
                self.df.at[book_index[0], 'copies'] = new_copies

            # Update the is_loaned and available fields
            self._update_is_loaned_and_available()

            # Save the updated DataFrame back to the CSV file
            self.df.to_csv(self.csv_file, index=False)
        else:
            print(f"Book with title '{title}' not found.")

    def loan_book(self, book_title, user):# need to check  who to loan??? is it a user? a librarian? what is is?
        """Loan a book to a user."""
        book_index = self.df[self.df['title'] == book_title].index

        if not book_index.empty:
            book = self.df.iloc[book_index[0]]
            if book['is_loaned'] == 'Yes':
                print(f"'{book_title}' is already loaned out.")
                self.waiting_list.add_to_waitlist(user, book_title)
            else:
                print(f"'{book_title}' has been loaned to {user.username}.")
                # Update book status
                self.df.at[book_index[0], 'loaned'] += 1
                self.df.at[book_index[0], 'available'] -= 1
                if self.df.at[book_index[0], 'available'] == 0:
                    self.df.at[book_index[0], 'is_loaned'] = 'Yes'
                self.df.to_csv(self.csv_file, index=False)
        else:
            print(f"Book with title '{book_title}' not found.")

    def return_book(self, book_title, user):
        """Return a loaned book."""
        book_index = self.df[self.df['title'] == book_title].index

        if not book_index.empty:
            book = self.df.iloc[book_index[0]]
            if book['loaned'] > 0:
                print(f"'{book_title}' has been returned by {user.username}.")
                # Update book status
                self.df.at[book_index[0], 'loaned'] -= 1
                self.df.at[book_index[0], 'available'] += 1
                if self.df.at[book_index[0], 'available'] > 0:
                    self.df.at[book_index[0], 'is_loaned'] = 'No'
                self.df.to_csv(self.csv_file, index=False)
                # Notify user in the waiting list (if any)
                self.waiting_list.notify_user()
            else:
                print(f"Book '{book_title}' wasn't loaned out.")
        else:
            print(f"Book with title '{book_title}' not found.")

    def search_books(self, query, search_type="name"):
        """Search for books based on the query and search type."""
        searcher = BookSearcher()
        return searcher.search(self.df, query, search_type)

    def get_all_books(self):
        """Get all books in the library."""
        return self.df
