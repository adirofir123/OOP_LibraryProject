import tkinter as tk
from tkinter import messagebox

class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("600x400")

        # Initialize user data (mock example, replace with database or CSV file logic)
        self.users = {"admin": "admin"}  # Example: username: password

        # Display the welcome screen
        self.welcome_screen()

    def welcome_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Welcome to Library Management System", font=("Helvetica", 16)).pack(pady=20)

        tk.Button(self.root, text="Log In", font=("Helvetica", 14), command=self.login_screen).pack(pady=10)
        tk.Button(self.root, text="Register", font=("Helvetica", 14), command=self.register_screen).pack(pady=10)

    def login_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Log In", font=("Helvetica", 16)).pack(pady=20)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def login():
            username = username_entry.get()
            password = password_entry.get()
            if username in self.users and self.users[username] == password:
                messagebox.showinfo("Success", "Login successful!")
                self.main_menu()
            else:
                messagebox.showerror("Error", "Invalid username or password")

        tk.Button(self.root, text="Log In", command=login).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack(pady=10)

    def register_screen(self):
        self.clear_window()

        tk.Label(self.root, text="Register", font=("Helvetica", 16)).pack(pady=20)

        tk.Label(self.root, text="Username:").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password:").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def register():
            username = username_entry.get()
            password = password_entry.get()
            if username in self.users:
                messagebox.showerror("Error", "Username already exists")
            elif not username or not password:
                messagebox.showerror("Error", "Username and password cannot be empty")
            else:
                self.users[username] = password
                messagebox.showinfo("Success", "Registration successful!")
                self.welcome_screen()

        tk.Button(self.root, text="Register", command=register).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.welcome_screen).pack(pady=10)

    def main_menu(self):
        self.clear_window()

        tk.Label(self.root, text="Main Menu", font=("Helvetica", 16)).pack(pady=20)

        menu_options = [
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
            ("Logout", self.logout)
        ]

        for option, command in menu_options:
            tk.Button(self.root, text=option, font=("Helvetica", 12), command=command).pack(pady=5)

    def add_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Add Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional fields for book entry will be added here.

    def remove_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic for removing a book will be added here.

    def update_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Update Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional fields for updating a book will be added here.

    def search_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Search Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional fields for searching a book will be added here.

    def check_availability_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Check Availability", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic for checking availability will be added here.

    def lend_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Lend Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional fields for lending a book will be added here.

    def show_all_books_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Show All Books", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic to display all books will be added here.

    def return_book_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Return Book", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic for returning a book will be added here.

    def add_to_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Add to Waiting List", font=("Helvetica", 16)).pack(pady=20)
        # Additional fields for adding to the waiting list will be added here.

    def remove_from_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Remove from Waiting List", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic for removing from the waiting list will be added here.

    def show_waiting_list_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Show Waiting List", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic to display a waiting list will be added here.

    def notify_user_screen(self):
        self.clear_window()
        tk.Label(self.root, text="Notify User", font=("Helvetica", 16)).pack(pady=20)
        # Additional logic for notifying a user will be added here.

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.welcome_screen()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# Main application execution
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)
    root.mainloop()
