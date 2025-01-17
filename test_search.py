from unittest import TestCase
import pandas as pd
from search import *


class TestDisplayAndSearch(TestCase):
    def test_display_available_books(self):
        df_books = df = pd.read_csv("books.csv")
        # how to use it in the main
        # start
        sub_df = DisplayBooks.display_available_books(df_books)
        print(sub_df.to_string(index=False))
        # end
        assert (len(sub_df) > 0)  # if sub df not empty test pass

    def test_display_borrowed_books(self):
        df_books = df = pd.read_csv("books.csv")
        # how to use it in the main
        # start
        sub_df = DisplayBooks.display_borrowed_books(df_books)
        print(sub_df.to_string(index=False))
        # end
        assert (len(sub_df) > 0)  # if sub df not empty test pass

    def test_display_popular_books(self):# not a real test just show how to use in the main
        df = pd.read_csv("books.csv")
        # how to use it in the main
        # start
        sub_df = DisplayBooks.display_popular_books(df)
        print(sub_df.to_string(index=False))
        #end
        assert(True)

    def test_search_by_title1(self):  # Looking for a book that exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "The Catcher in the Rye"
        # how to use it in the main
        # start
        strategy_a = SearchByTitle()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        if (len(sub_df) > 0):
            print("Search book: " + searchfiled + " by name completed successfully")
        else:
            print("Search book: " + searchfiled + " Search book" + searchfiled + " by name  fail")
        print(sub_df.to_string(index=False))  # print like these!!!
        # end
        assert (len(sub_df) > 0)  # if sub df not empty test pass

    def test_search_by_title2(self):  # Looking for a book that  not exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "blabla"
        # how to use it in the main
        # start
        strategy_a = SearchByTitle()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        print(sub_df.to_string(index=False))
        # end
        assert (len(sub_df) == 0)  # if sub df not empty test pass

    def test_search_by_autor1(self):  # Looking for a book that exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "J.D. Salinger"
        # how to use it in the main
        # start
        strategy_a = SearchByAuthor()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        if (len(sub_df) > 0):
            print("Search book: " + searchfiled + " by autor completed successfully")
        else:
            print("Search book: " + searchfiled + " Search book" + searchfiled + " by autor  fail")
        print(sub_df.to_string(index=False))  # print like these!!!
        # end
        assert (len(sub_df) > 0)  # if sub df not empty test pass

    def test_search_by_autor2(self):  # Looking for a book that  not exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "blabla"
        # how to use it in the main
        # start
        strategy_a = SearchByAuthor()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        print(sub_df.to_string(index=False))
        # end
        assert (len(sub_df) == 0)  # if sub df not empty test pass

    def test_search_by_genre1(self):  # Looking for a book that exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "Fiction"
        # how to use it in the main
        # start
        strategy_a = SearchByGenre()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        if (len(sub_df) > 0):
            print("Displayed book by category successfully")
        else:
            print("Displayed book by category fail")
        print(sub_df.to_string(index=False))  # print like these!!!
        # end
        assert (len(sub_df) > 0)

    def test_search_by_genre2(self):  # Looking for a book that  not exists
        df_books = df = pd.read_csv("books.csv")
        searchfiled = "blabla"
        # how to use it in the main
        # start
        strategy_a = SearchByGenre()
        context_search = ContextSearchSTRATEGY(strategy_a)
        sub_df = context_search.execute_strategy(df_books, searchfiled)
        print(sub_df.to_string(index=False))
        # end
        assert (len(sub_df) == 0)  # if sub df not empty test pass




