import unittest
import pandas as pd
import os
from Librarian import Librarian


class TestLibrarian(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Create a test CSV file for all tests
        cls.test_csv = 'test_books.csv'
        data = {
            'title': ['Test Book'],
            'author': ['Test Author'],
            'is_loaned': ['No'],
            'copies': [2],
            'genre': ['Test Genre'],
            'year': [2020],
            'available': [2],
            'waiting_list': [str([])]
        }
        pd.DataFrame(data).to_csv(cls.test_csv, index=False)

    @classmethod
    def tearDownClass(cls):
        # Remove the test CSV file after all tests
        if os.path.exists(cls.test_csv):
            os.remove(cls.test_csv)

    def setUp(self):
        # Load the librarian instance with the test CSV before each test
        self.librarian = Librarian(self.test_csv)

    def test_add_book(self):
        self.librarian.add_book('New Book', 'New Author', 3, 'New Genre', 2021)
        exists = 'New Book' in self.librarian.df["title"].values
        self.assertTrue(exists, "Book was not added successfully.")

    def test_remove_book(self):
        self.librarian.add_book('To Remove', 'Author', 1, 'Genre', 2020)
        self.librarian.remove_book('To Remove')
        exists = 'To Remove' in self.librarian.df["title"].values
        self.assertFalse(exists, "Book was not removed successfully.")

    def test_update_book(self):
        self.librarian.add_book('Old Title', 'Author', 1, 'Genre', 2020)
        self.librarian.update_book('Old Title', title='Updated Title')
        exists = 'Updated Title' in self.librarian.df["title"].values
        self.assertTrue(exists, "Book was not updated successfully.")
        old_exists = 'Old Title' in self.librarian.df["title"].values
        self.assertFalse(old_exists, "Old title still exists after update.")

    def test_check_availability(self):
        self.librarian.add_book('Availability Test', 'Author', 5, 'Genre', 2020)
        self.librarian.check_availability('Availability Test')
        available_copies = self.librarian.df.loc[self.librarian.df['title'] == 'Availability Test', 'available'].iloc[0]
        self.assertEqual(available_copies, 5, "Availability check did not return the correct count.")

    def test_lend_book(self):
        self.librarian.add_book('Lend Test', 'Author', 1, 'Genre', 2020)
        self.librarian.lend_book('Lend Test', 'User', 'email@example.com', '1234567890')
        available_copies = self.librarian.df.loc[self.librarian.df['title'] == 'Lend Test', 'available'].iloc[0]
        self.assertEqual(available_copies, 0, "Book was not lent correctly.")

    def test_return_book(self):
        self.librarian.add_book('Return Test', 'Author', 1, 'Genre', 2020)
        self.librarian.lend_book('Return Test', 'User', 'email@example.com', '1234567890')
        self.librarian.return_book('Return Test')
        available_copies = self.librarian.df.loc[self.librarian.df['title'] == 'Return Test', 'available'].iloc[0]
        self.assertEqual(available_copies, 1, "Book was not returned correctly.")

    def test_add_to_waiting_list(self):
        self.librarian.add_book('Waiting List Test', 'Author', 0, 'Genre', 2020)
        self.librarian.add_to_waiting_list('Waiting List Test', 'User', 'email@example.com', '1234567890')
        waiting_list = eval(self.librarian.df.loc[self.librarian.df['title'] == 'Waiting List Test', 'waiting_list'].iloc[0])
        self.assertTrue(any(user['name'] == 'User' for user in waiting_list), "User was not added to the waiting list.")

    def test_remove_from_waiting_list(self):
        self.librarian.add_book('Remove Waiting Test', 'Author', 0, 'Genre', 2020)
        self.librarian.add_to_waiting_list('Remove Waiting Test', 'User', 'email@example.com', '1234567890')
        self.librarian.remove_from_waiting_list('Remove Waiting Test', 'User', '1234567890')
        waiting_list = eval(self.librarian.df.loc[self.librarian.df['title'] == 'Remove Waiting Test', 'waiting_list'].iloc[0])
        self.assertFalse(any(user['name'] == 'User' for user in waiting_list), "User was not removed from the waiting list.")

    def test_get_waiting_list(self):
        self.librarian.add_book('Waiting List Display Test', 'Author', 0, 'Genre', 2020)
        self.librarian.add_to_waiting_list('Waiting List Display Test', 'User', 'email@example.com', '1234567890')
        self.librarian.get_waiting_list('Waiting List Display Test')


if __name__ == '__main__':
    unittest.main()
