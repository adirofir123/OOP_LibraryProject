import tkinter as tk
from tkinter import messagebox

import pandas as pd

from Librarian import Librarian
from Manage_Users import Manage_Users
from search import *
from logger import logger

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.manager = Manage_Users()
        self.librarian = Librarian('books.csv')

        self.welcome_screen()

    def welcome_screen(self):
        self.clear_window()

        label = tk.Label(self.root, text="Welcome to Library Management System", font=("Arial", 16))
        label.pack(pady=20)

        login_button = tk.Button(self.root, text="Login", command=self.login_screen, width=20)
        login_button.pack(pady=10)

        register_button = tk.Button(self.root, text="Register", command=self.register_screen, width=20)
        register_button.pack(pady=10)

    def login_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Login", font=("Arial", 14)).pack(pady=10)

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
                logger.info("logged in successfully")
                self.main_menu()
            else:
                messagebox.showerror("Error", "Login failed. Incorrect username or password.")
                logger.info("logged in fail")


        tk.Button(self.root, text="Login", command=attempt_login).pack(pady=10)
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

            try:
                status = self.manager.signup(username, password)

                if status == "success":
                    messagebox.showinfo("Success", "User registered successfully!")
                    logger.info("registered successfully")
                    self.welcome_screen()
                else:
                    messagebox.showerror("Error", "Username already taken.")
                    logger.info("registered fail")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to register user: {e}")
                logger.info("register fail")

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
            ("View Books", self.show_all_books_screen),
            ("Return Book", self.return_book_screen),
            ("Add to Waiting List", self.add_to_waiting_list_screen),
            ("Remove from Waiting List", self.remove_from_waiting_list_screen),
            ("Show Waiting List", self.show_waiting_list_screen),
            ("Notify User", self.notify_user_screen),
            ("Logout", self.logout)
        ]

        for text, command in options:
            tk.Button(self.root, text=text, command=command, width=25).pack(pady=5)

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
        df_books=pd.read_csv("Books.csv")
        strategy_a = SearchByTitle()
        strategy_b = SearchByAuthor()
        strategy_c = SearchByGenre()
        context_search = ContextSearchSTRATEGY(strategy_a)
        if search_by.lower() == "title":
            sub_df = context_search.execute_strategy(df_books, term)
            sub_df = sub_df.iloc[:, :3].head(1)
            if sub_df.empty:
                messagebox.showinfo("error ", "no book found")
                logger.info(f"Search Book '{term}' by name completed fail")
            else:
                sub_df = sub_df.iloc[:, :3].head(1)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("book was found",sub_df)
                logger.info(f"Search Book '{term}' by name completed successfully")
        if search_by.lower() == "author":
            context_search.set_strategy(strategy_b)
            sub_df = context_search.execute_strategy(df_books, term)
            if sub_df.empty:
                messagebox.showinfo("error ", "no book found")
                logger.info(f"Search Book '{term}' by author completed fail")
            else:
                sub_df = sub_df.iloc[:, :3].head(1)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("book was found", sub_df)
                logger.info(f"Search Book '{term}' by author completed successfully")
        if search_by.lower() == "genre":
            context_search.set_strategy(strategy_c)
            sub_df = context_search.execute_strategy(df_books, term)
            if sub_df.empty:
                messagebox.showinfo("error ","no book found")
                logger.info(f"Search Book '{term}' by genre completed fail")
            else:
                sub_df = sub_df.iloc[:, :3].head(10)
                sub_df = sub_df.to_string(index=False)
                messagebox.showinfo("books was found", sub_df)
                logger.info(f"Search Book '{term}' by genre completed successfully")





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
                status = self.librarian.add_book(title, author, int(copies), genre, int(year))

                if status == "success":
                    messagebox.showinfo("Success", f"Book '{title}' added successfully!")
                    logger.info("Book added successfully")
                else:
                    messagebox.showerror("Error", f"Failed to add book '{title}'.")
                    logger.info("Book added fail")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add book: {e}")
                logger.info("Book added fail")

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
                status = self.librarian.remove_book(title)

                if status == "success":
                    messagebox.showinfo("Success", f"Book '{title}' removed successfully!")
                    logger.info("Book removed successfully")
                else:
                    messagebox.showerror("Error", f"Book '{title}' not found.")
                    logger.error("Book removed fail")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove book: {e}")
                logger.error("Book removed fail")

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
                logger.info("Book updated successfully")
                self.main_menu()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update book: {e}")
                logger.info("Book updated fail")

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
                status = self.librarian.lend_book(title, name, email, phone_num)

                if status == "success":
                    messagebox.showinfo("Success", f"Book '{title}' lent to '{name}'!")
                    logger.info("Book borrowed successfully")

                elif status == "waiting_list":
                    messagebox.showinfo("Waiting List", f"Book '{title}' is not available. Added to waiting list.")
                    logger.info("Book borrowed fail")
                    logger.info(f"Book '{title}' added to waiting list for {name}.")

                else:
                    messagebox.showerror("Error", f"Book '{title}' not found.")
                    logger.info("Book borrowed fail")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to lend book: {e}")
                logger.info("Book borrowed fail")

        tk.Button(self.root, text="Lend Book", command=lend_book).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def show_all_books_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Library Books", font=("Arial", 16)).pack(pady=10)

        books = self.librarian.get_all_books()

        if books.empty:
            tk.Label(self.root, text="No books found!").pack(pady=10)
            logger.info("Displayed all books fail")
        else:
            logger.info("Displayed all books successfully")
            text_widget = tk.Text(self.root, width=100, height=10, wrap="word")
            text_widget.pack(pady=10)
            text_widget.insert(tk.END, "Title | Author | Genre | Year | Copies\n")
            text_widget.insert(tk.END, "-" * 50 + "\n")

            for _, row in books.iterrows():
                text_widget.insert(tk.END,
                                   f"{row['title']} | {row['author']} | {row['genre']} | {row['year']} | {row['copies']}\n")

            text_widget.config(state=tk.DISABLED)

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
                status = self.librarian.return_book(title)
                if status == "success":
                    messagebox.showinfo("Success", f"Book '{title}' returned successfully!")
                    logger.info(f"Book returned successfully")
                    self.main_menu()
                else:
                    messagebox.showerror("Error", f"Book '{title}' not found.")
                    logger.info(f"Book returned fail")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to return book: {e}")
                logger.info(f"Book returned fail")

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

        tk.Label(self.root, text="Email:").pack()
        email_entry = tk.Entry(self.root)
        email_entry.pack()

        tk.Label(self.root, text="Phone Number:").pack()
        phone_num_entry = tk.Entry(self.root)
        phone_num_entry.pack()

        def add_to_waiting_list():
            title = title_entry.get()
            username = username_entry.get()
            email = email_entry.get()
            phone_num = phone_num_entry.get()

            try:
                status = self.librarian.add_to_waiting_list(title, username, email, phone_num)

                if status == "success":
                    messagebox.showinfo("Success", f"Added '{username}' to the waiting list for '{title}'!")
                    logger.info(f"Added '{username}' to the waiting list for '{title}' successfully")
                    self.main_menu()
                else:
                    messagebox.showerror("Error", f"Book '{title}' not found.")
                    logger.info(
                        f"Failed to add '{username}' to the waiting list for '{title}': Book not found.")  # Log failure
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add to waiting list: {e}")
                logger.info(
                    f"Error while adding '{username}' to the waiting list for '{title}': {e}")  # Log any unexpected error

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
                status = self.librarian.remove_from_waiting_list(title, username)

                if status == "success":
                    messagebox.showinfo("Success", f"Removed '{username}' from the waiting list for '{title}'!")
                    logger.info(
                        f"Removed '{username}' from the waiting list for '{title}' successfully.")
                    self.main_menu()
                else:
                    messagebox.showerror("Error",
                                         f"'{username}' not found in waiting list for {title}.")
                    logger.info(
                        f"Failed to remove '{username}' from the waiting list for '{title}'.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove from waiting list: {e}")
                logger.error(
                    f"Error while removing '{username}' from the waiting list for '{title}': {e}")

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
                logger.info(f"Added a notification to '{username}' successfully")
                self.main_menu()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to notify user: {e}")
                logger.info(f"Added a notification to '{username}' fail")

        tk.Button(self.root, text="Notify User", command=notify_user).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            try:
                logger.info("log out successfully.")
                self.welcome_screen()

            except Exception as e:
                logger.error("log out fail")
                messagebox.showerror("Error", "Logout failed. Please try again.")

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()

