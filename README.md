# 📚 OOP Library Management System

A Python-based object-oriented library system managed by librarians, implementing key design patterns for modularity and scalability.

---

## 💡 Overview

This project simulates a library environment where **librarians** register, log in, and manage library operations. Each action is securely tracked, and the system includes user notification, book management, and advanced search functionality.

---

## ✅ Features

- 🔐 **Librarian Login & Registration**
  - Secure sign-up with **password encryption**
  - Login required before accessing any system features

- 📚 **Book Management**
  - Lend and return books
  - Update book details
  - Track book availability

- 📄 **Waitlist Handling**
  - Add/remove clients from book-specific waiting lists
  - Get notified when books return to stock

- 🔍 **Search System**
  - Search by **title**, **author**, or **genre**
  - Strategy pattern used to switch between search methods

- 🔔 **User Notification**
  - Notify users when books become available

- 🧾 **Logger**
  - Every librarian action is recorded into a log file for auditing

---

## 🛠️ Technologies Used

- Python 3
- CSV files for data storage (`books.csv`, `user.csv`)
- Built-in logging module
- OOP Design Principles
- Test scripts for major components

---

## 🧠 Design Patterns

- **Factory Pattern** → `bookfactory.py`: creates book instances
- **Observer Pattern** → `notification.py`: handles user notification logic
- **Strategy Pattern** → `search.py`: implements pluggable search methods
- **Iterator Pattern** → *(Note: pandas' built-in iterators were preferred over custom ones for efficiency)*

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/adirofir123/OOP_LibraryProject.git
   cd OOP_LibraryProject
