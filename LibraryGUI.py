import tkinter as tk
from tkinter import messagebox

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")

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

        tk.Button(self.root, text="Log In", command=lambda: self.main_menu()).pack(pady=10)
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

        tk.Button(self.root, text="Register", command=lambda: messagebox.showinfo("Info", "User Registered Successfully")).pack(pady=10)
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
            ("Log Out", self.logout)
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
        # Placeholder: Replace with actual search logic
        messagebox.showinfo("Search", f"Searching for {term} by {search_by}")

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

        tk.Button(self.root, text="Add Book", command=lambda: self.add_book(title_entry.get(), author_entry.get(), copies_entry.get(), genre_entry.get(), year_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def add_book(self, title, author, copies, genre, year):
        # Placeholder: Replace with actual add book logic
        messagebox.showinfo("Add Book", f"Added book: {title}, {author}, {copies}, {genre}, {year}")

    def remove_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Button(self.root, text="Remove Book", command=lambda: self.remove_book(title_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def remove_book(self, title):
        # Placeholder: Replace with actual remove book logic
        messagebox.showinfo("Remove Book", f"Removed book: {title}")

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

        tk.Button(self.root, text="Update Book", command=lambda: self.update_book(old_title_entry.get(), new_title_entry.get(), author_entry.get(), genre_entry.get(), year_entry.get(), copies_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def update_book(self, old_title, new_title, author, genre, year, copies):
        # Placeholder: Replace with actual update book logic
        messagebox.showinfo("Update Book", f"Updated book: {old_title} -> {new_title}, {author}, {copies}, {genre}, {year}")

    def check_availability_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Check Availability", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Enter Book Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Button(self.root, text="Check Availability",
                  command=lambda: self.check_availability(title_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def check_availability(self, title):
        if title:
            # Placeholder: Replace with actual logic to check availability from a database or list
            # Simulating availability result
            is_available = True  # Example result
            if is_available:
                messagebox.showinfo("Check Availability", f"The book '{title}' is available.")
            else:
                messagebox.showinfo("Check Availability", f"The book '{title}' is not available.")
        else:
            messagebox.showwarning("Warning", "Title cannot be empty.")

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

        tk.Button(
            self.root,
            text="Lend Book",
            command=lambda: self.lend_book(
                title_entry.get(), name_entry.get(), email_entry.get(), phone_entry.get()
            )
        ).pack(pady=10)

        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def lend_book(self, title, username):
        # Placeholder: Replace with actual lend book logic
        messagebox.showinfo("Lend Book", f"Lent book '{title}' to user '{username}'")

    def show_all_books_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Library Books", font=("Arial", 16)).pack(pady=10)
        # Placeholder for book display (should be replaced with actual book list)
        tk.Label(self.root, text="Displaying all books...").pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def return_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Return Book", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Button(self.root, text="Return Book",
                  command=lambda: self.return_book(title_entry.get(), username_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def return_book(self, title, username):
        # Placeholder: Replace with actual return book logic
        messagebox.showinfo("Return Book", f"Returned book '{title}' from user '{username}'")

    def add_to_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Add to Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Button(self.root, text="Add to Waiting List",
                  command=lambda: self.add_to_waiting_list(title_entry.get(), username_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def add_to_waiting_list(self, title, username):
        # Placeholder: Replace with actual waiting list logic
        messagebox.showinfo("Waiting List", f"Added '{username}' to the waiting list for '{title}'")

    def remove_from_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove from Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Button(self.root, text="Remove from Waiting List",
                  command=lambda: self.remove_from_waiting_list(title_entry.get(), username_entry.get())).pack(
            pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def remove_from_waiting_list(self, title, username):
        # Placeholder: Replace with actual remove logic
        messagebox.showinfo("Waiting List", f"Removed '{username}' from the waiting list for '{title}'")

    def show_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Show Waiting List", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Title:").pack()
        title_entry = tk.Entry(self.root)
        title_entry.pack()

        tk.Button(self.root, text="Show Waiting List",
                  command=lambda: self.show_waiting_list(title_entry.get())).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def show_waiting_list(self, title):
        # Placeholder: Replace with actual waiting list display logic
        messagebox.showinfo("Waiting List", f"Waiting list for '{title}'")

    def notify_user_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Notify User", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Button(self.root, text="Notify User", command=lambda: self.notify_user(username_entry.get())).pack(
            pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def notify_user(self, username):
        # Placeholder: Replace with actual notify logic
        messagebox.showinfo("Notify User", f"Notification sent to '{username}'")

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

