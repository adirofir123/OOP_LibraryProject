import sys
import tkinter as tk
from tkinter import messagebox

from Notifications import*
import pandas as pd

from Librarian import Librarian
from Manage_Users import Manage_Users
from search import *

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.manager = Manage_Users()
        self.librarian = Librarian('books.csv')

        # Welcome Screen
        self.welcome_screen()

    def welcome_screen(self):
        self.clear_window()

        label = tk.Label(self.root, text="Welcome to Library Management System", font=("Arial", 16))
        label.pack(pady=20)

        login_button = tk.Button(self.root, text="Log In", command=self.login_screen, width=20)
        login_button.pack(pady=10)

        register_button = tk.Button(self.root, text="Register", command=self.register_screen, width=20)
        register_button.pack(pady=10)

    def login_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Log In", font=("Arial", 14)).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def attempt_login():
            username = username_entry.get()
            password = password_entry.get()
            if self.manager.login(username, password):
                messagebox.showinfo("Success", "Login successful!")
                self.main_menu()
            else:
                messagebox.showerror("Error", "Login failed. Incorrect username or password.")

        tk.Button(self.root, text="Log In", command=attempt_login).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack(pady=5)

    def register_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Register", font=("Arial", 14)).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def attempt_register():
            username = username_entry.get()
            password = password_entry.get()
            if self.manager.signup(username, password):
                messagebox.showinfo("Success", "User registered successfully!")
                self.welcome_screen()
            else:
                messagebox.showerror("Error", "Username already taken.")

        tk.Button(self.root, text="Register", command=attempt_register).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack(pady=5)

    def main_menu(self):
        self.clear_window()

        tk.Label(self.root, text="Main Menu", font=("Arial", 16)).pack(pady=10)

        options = [
            ("Add Book", self.add_book_screen),
            ("Remove Book", self.remove_book_screen),
            ("Update Book", self.update_book_screen),

            ("Search Book", self.search_book_screen),
            ("Check Availability", self.check_availability_screen),
            ("Lend Book", self.lend_book_screen),
            ("Show All Books", self.show_all_books_screen),
            ("Return Book", self.return_book_screen),
            ("Add to Waiting List", self.add_to_waiting_list_screen),
            ("Remove from Waiting List", self.remove_from_waiting_list_screen),
            ("Show Waiting List", self.show_waiting_list_screen),
            ("Notify User", self.notify_user_screen),
            ("view books",self.display3buttons),
            ("Log Out", self.logout)
        ]

        for text, command in options:
            tk.Button(self.root, text=text, command=command, width=25).pack(pady=5)
    def notification(self,book):
        obs = LibrianObserver(self.manager.username)
        notify = Notify()
        notify.register(obs)
        df=pd.read_csv("book")
        if not df.loc[df["title"] == book, df.columns[-1]].empty:
            str_notify=notify.notify(book)
            messagebox.showinfo("notify", str_notify)

    def display3buttons(self):
        self.clear_window()
        df_books = pd.read_csv("Books.csv")
        button1 = tk.Button(root, text="show available books", command=lambda: self.display(df_books, "available"))
        button1.pack(pady=20)
        button2 = tk.Button(root, text="show borrowed books ", command=lambda: self.display(df_books, "borrowed"))
        button2.pack(pady=20)
        button3 = tk.Button(root, text="show popular books", command=lambda: self.display(df_books, "popular"))
        button3.pack(pady=20)
        back=tk.Button(root,text="back",command=self.main_menu)
        back.pack(pady=15)
    def display(self, df, field):
        sub_df= 1
        if field == "available":
            sub_df = DisplayBooks.display_available_books(df)
        if field == "borrowed":
            sub_df = DisplayBooks.display_borrowed_books(df)
        if field == "popular":
            sub_df = DisplayBooks.display_popular_books(df)
        text = sub_df.to_string(index=False)
        newindow = tk.Toplevel(root)
        newindow.title("Book Details")
        label = tk.Label(newindow, text=text, wraplength=800, justify="center")
        label.pack(pady=100,padx=100)
        close_button = tk.Button(newindow, text="Close", command=newindow.destroy)
        close_button.pack(pady=5)
    def search_book_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Search Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Search by:").pack(pady=5)
        search_options = ["Title", "Author", "Genre"]
        search_var = tk.StringVar(value="Title")

        for option in search_options:
            tk.Radiobutton(self.root, text=option, variable=search_var, value=option).pack(anchor="w")

        tk.Label(self.root, text="Enter Search Term:").pack(pady=5)
        search_entry = tk.Entry(self.root)
        search_entry.pack()

        tk.Button(self.root, text="Search", command=lambda: self.perform_search(search_var.get(), search_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def perform_search(self, search_by, term):
        # Placeholder: Replace with actual search logic
        df_books=pd.read_csv("Books.csv")
        strategy_a = SearchByTitle()
        strategy_b = SearchByAuthor()
        strategy_c = SearchByGenre()
        context_search = ContextSearchSTRATEGY(strategy_a)
        if(search_by.lower() == "title"):
            sub_df = context_search.execute_strategy(df_books, term)
            sub_df = sub_df.iloc[:, :3].head(1)
            if sub_df.empty:
                messagebox.showinfo("eror ", "no book found")
            else:
                sub_df = sub_df.iloc[:, :3].head(1)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("book was found",sub_df)
        if(search_by.lower() == "author"):
            context_search.set_strategy(strategy_b)
            sub_df = context_search.execute_strategy(df_books, term)
            if sub_df.empty:
                messagebox.showinfo("eror ", "no book found")
            else:
                sub_df = sub_df.iloc[:, :3].head(1)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("book was found", sub_df)
        if(search_by.lower() == "genre"):
            context_search.set_strategy(strategy_c)
            sub_df = context_search.execute_strategy(df_books, term)
            if sub_df.empty:
                messagebox.showinfo("eror ","no book found")
            else:
                sub_df = sub_df.iloc[:, :3].head(10)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("books was found", sub_df)




    def add_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Add Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Author:").pack()
        author_entry = tk.Entry(self.root)
        author_entry.pack()

        tk.Label(self.root, text="Copies:").pack()
        copies_entry = tk.Entry(self.root)
        copies_entry.pack()

        tk.Label(self.root, text="Genre:").pack()
        genre_entry = tk.Entry(self.root)
        genre_entry.pack()

        tk.Label(self.root, text="Year:").pack()
        year_entry = tk.Entry(self.root)
        year_entry.pack()

        def add_book():
            title = title_entry.get()
            author = author_entry.get()
            copies = copies_entry.get()
            genre = genre_entry.get()
            year = year_entry.get()

            try:
                # Add the book using the Librarian's add_book method
                self.librarian.add_book(title, author, int(copies), genre, int(year))
                messagebox.showinfo("Success", f"Book '{title}' added successfully!")
                self.main_menu()  # Return to the main menu after adding the book
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add book: {e}")

        tk.Button(self.root, text="Add Book", command=add_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def remove_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        def remove_book():
            title = title_entry.get()
            try:
                self.librarian.remove_book(title)
                messagebox.showinfo("Success", f"Book '{title}' removed successfully!")
                self.main_menu()  # Return to the main menu after removing the book
            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove book: {e}")

        tk.Button(self.root, text="Remove Book", command=remove_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def update_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Update Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Old Title:").pack()
        old_title_entry = tk.Entry(self.root)
        old_title_entry.pack()

        tk.Label(self.root, text="New Title:").pack()
        new_title_entry = tk.Entry(self.root)
        new_title_entry.pack()

        tk.Label(self.root, text="Author:").pack()
        author_entry = tk.Entry(self.root)
        author_entry.pack()

        tk.Label(self.root, text="Genre:").pack()
        genre_entry = tk.Entry(self.root)
        genre_entry.pack()

        tk.Label(self.root, text="Year:").pack()
        year_entry = tk.Entry(self.root)
        year_entry.pack()

        tk.Label(self.root, text="Copies:").pack()
        copies_entry = tk.Entry(self.root)
        copies_entry.pack()

        def update_book():
            old_title = old_title_entry.get()
            new_title = new_title_entry.get()
            author = author_entry.get()
            genre = genre_entry.get()
            year = year_entry.get()
            copies = copies_entry.get()

            try:
                self.librarian.update_book(old_title, new_title, author, genre, int(year), int(copies))
                messagebox.showinfo("Success", f"Book '{old_title}' updated successfully!")
                self.main_menu()  # Return to the main menu after updating the book
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update book: {e}")

        tk.Button(self.root, text="Update Book", command=update_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def check_availability_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Check Availability", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Enter Book Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        def check_availability():
            title = title_entry.get()
            self.librarian.check_availability(title)

        tk.Button(self.root, text="Check Availability", command=check_availability).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def lend_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Lend Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Name:").pack()
        name_entry = tk.Entry(self.root)
        name_entry.pack()

        tk.Label(self.root, text="Email:").pack()
        email_entry = tk.Entry(self.root)
        email_entry.pack()

        tk.Label(self.root, text="Phone Number:").pack()
        phone_entry = tk.Entry(self.root)
        phone_entry.pack()

        def lend_book():
            title = title_entry.get()
            name = name_entry.get()
            email = email_entry.get()
            phone_num = phone_entry.get()

            try:
                self.librarian.lend_book(title, name, email, phone_num)
                messagebox.showinfo("Success", f"Book '{title}' lent to '{name}'!")
                self.main_menu()  # Return to the main menu after lending the book
            except Exception as e:
                messagebox.showerror("Error", f"Failed to lend book: {e}")

        tk.Button(self.root, text="Lend Book", command=lend_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def show_all_books_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Library Books", font=("Arial", 16)).pack(pady=10)

        books = self.librarian.get_all_books()  # This will get the DataFrame of all books

        if books.empty:  # Check if the DataFrame is empty
            tk.Label(self.root, text="No books found!").pack(pady=10)
        else:
            # Create a text box to display the list of books
            text_widget = tk.Text(self.root, width=100, height=10, wrap="word")
            text_widget.pack(pady=10)
            text_widget.insert(tk.END, "Title | Author | Genre | Year | Copies\n")
            text_widget.insert(tk.END, "-" * 50 + "\n")

            for _, row in books.iterrows():  # Iterate through each row of the DataFrame
                text_widget.insert(tk.END,
                                   f"{row['title']} | {row['author']} | {row['genre']} | {row['year']} | {row['copies']}\n")

            text_widget.config(state=tk.DISABLED)  # Make the text widget read-only

        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def return_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Return Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()


        def return_book():
            title = title_entry.get()

            try:
                self.librarian.return_book(title)
                messagebox.showinfo("Success", f"Book '{title}' returned'!")
                self.main_menu()  # Return to the main menu after returning the book
            except Exception as e:
                messagebox.showerror("Error", f"Failed to return book: {e}")

        tk.Button(self.root, text="Return Book", command=return_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def add_to_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Add to Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        def add_to_waiting_list():
            title = title_entry.get()
            username = username_entry.get()

            try:
                self.librarian.add_to_waiting_list(title, username)
                messagebox.showinfo("Success", f"Added '{username}' to the waiting list for '{title}'!")
                self.main_menu()  # Return to the main menu after adding to the waiting list
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add to waiting list: {e}")

        tk.Button(self.root, text="Add to Waiting List", command=add_to_waiting_list).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def remove_from_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove from Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        def remove_from_waiting_list():
            title = title_entry.get()
            username = username_entry.get()

            try:
                self.librarian.remove_from_waiting_list(title, username)
                messagebox.showinfo("Success", f"Removed '{username}' from the waiting list for '{title}'!")
                self.main_menu()  # Return to the main menu after removal
            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove from waiting list: {e}")

        tk.Button(self.root, text="Remove from Waiting List", command=remove_from_waiting_list).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def show_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Show Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        def show_waiting_list():
            title = title_entry.get()
            waiting_list = self.librarian.get_waiting_list(title)

            if not waiting_list:
                messagebox.showinfo("Waiting List", f"No one is waiting for '{title}'")
            else:
                # Display the waiting list
                waiting_list_str = "\n".join(waiting_list)
                messagebox.showinfo("Waiting List", f"Waiting list for '{title}':\n{waiting_list_str}")

        tk.Button(self.root, text="Show Waiting List", command=show_waiting_list).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def notify_user_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Notify User", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        def notify_user():
            username = username_entry.get()
            try:
                self.librarian.notify_user(username)
                messagebox.showinfo("Success", f"Notification sent to '{username}'!")
                self.main_menu()  # Return to the main menu after notifying the user
            except Exception as e:
                messagebox.showerror("Error", f"Failed to notify user: {e}")

        tk.Button(self.root, text="Notify User", command=notify_user).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.welcome_screen()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()

