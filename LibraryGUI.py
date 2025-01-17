import tkinter as tk
from tkinter import messagebox

# Function to handle the login
def login():
    username = entry_username.get()
    password = entry_password.get()

    # Placeholder for actual login logic (authentication with database)
    if username == "user" and password == "password":  # Replace with actual login logic
        open_main_menu()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# Function to open the main menu
def open_main_menu():
    login_window.destroy()  # Close the login window

    # Create the main menu window
    main_menu = tk.Tk()
    main_menu.title("Library Management System")

    tk.Button(main_menu, text="Manage Books", command=manage_books).pack(pady=10)
    tk.Button(main_menu, text="Manage Waiting List", command=manage_waiting_list).pack(pady=10)
    tk.Button(main_menu, text="Search Book", command=search_book).pack(pady=10)
    tk.Button(main_menu, text="Logout", command=main_menu.quit).pack(pady=10)

    main_menu.mainloop()

# Function for manage books (placeholder)
def manage_books():
    messagebox.showinfo("Manage Books", "This is where you can manage books.")

# Function for manage waiting list (placeholder)
def manage_waiting_list():
    messagebox.showinfo("Manage Waiting List", "This is where you can manage the waiting list.")

# Function for search book (placeholder)
def search_book():
    messagebox.showinfo("Search Book", "This is where you can search for a book.")

# Setup the login window
login_window = tk.Tk()
login_window.title("Login")

# Username
tk.Label(login_window, text="Username:").pack(pady=5)
entry_username = tk.Entry(login_window)
entry_username.pack(pady=5)

# Password
tk.Label(login_window, text="Password:").pack(pady=5)
entry_password = tk.Entry(login_window, show="*")
entry_password.pack(pady=5)

# Login Button
tk.Button(login_window, text="Sign In", command=login).pack(pady=10)

# Register Button (Placeholder for now)
tk.Button(login_window, text="Register", command=lambda: messagebox.showinfo("Register", "Registration functionality here")).pack(pady=5)

login_window.mainloop()
