from collections import deque

class WaitingList:
    def __init__(self):
        self.waiting_list = deque()

    def add_to_waitlist(self, user, book):
        self.waiting_list.append((user, book))
        print(f"User {user.username} added to waiting list for '{book.title}'.")

    def notify_user(self):
        if self.waiting_list:
            user, book = self.waiting_list.popleft()
            print(f"Notifying user '{user.username}': '{book.title}' is now available.")
