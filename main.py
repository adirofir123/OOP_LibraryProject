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
    print_hi('PyCharm')

    # print(books)
    # librarian1 = Librarian('books.csv')
    #
    # librarian1.add_book('benjamin','dor','drama','1233','4')
    #
    # print(books)



