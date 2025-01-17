import pandas as pd

from Librarian import Librarian


def print_hi(name):

    print(f'Hi, {name}')


pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
books = pd.read_csv('books.csv')


if __name__ == '__main__':
    librarian = Librarian('books.csv')
    #librarian.add_book('benjamin', 'benjamin', 3, 'benjamin', 3)
    #librarian.remove_book('benjamin')
    #librarian.remove_book('Philip')
    #librarian.update_book('benjamin','Philip','Philip','Philip',8,8)
    #librarian.check_availability('benjamin')
    #librarian.get_all_books()
    #librarian.lend_book('benjamin','adir','adir',5555)
    #librarian.return_book('benjamin')
    #librarian.remove_from_waiting_list('benjamin','adir',5555)
    #librarian.add_to_waiting_list('benjamin','adir','adir',5555)
    #librarian.get_waiting_list('benjamin')



