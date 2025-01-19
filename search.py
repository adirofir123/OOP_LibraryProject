

from abc import ABC, abstractmethod

from pandas.core.interchange.dataframe_protocol import DataFrame

# the interface of strategy
class SearchSTRATEGY(ABC):
    @abstractmethod
    def search(self,df,search_field) -> DataFrame:
        pass
# implement strategy
class SearchByTitle(SearchSTRATEGY):#srategy a
    def search(self, df, search_field) -> DataFrame:
        sub_df = df[df['title']==search_field]
        #print("	Search book " + search_field +"by name completed successfully")
        return sub_df

class SearchByAuthor(SearchSTRATEGY):#srategy b
    def search(self, df, search_field) -> DataFrame:
        sub_df = df[df['author']==search_field]
        #print("	Search book " + search_field + "by author name completed successfully")
        return sub_df

class SearchByGenre(SearchSTRATEGY):#srategy c
    def search(self, df, search_field) -> DataFrame:
        sub_df = df[df['genre'] == search_field]
        #print("	Search book " + search_field + "by category completed successfully")
        return sub_df

# the class that use strategy and can change the used strategy
class ContextSearchSTRATEGY:
    def __init__(self, strategy: SearchSTRATEGY):
        self.strategy  = strategy
    def set_strategy(self,strategy: SearchSTRATEGY):
         self.strategy = strategy
    def execute_strategy(self, df, search_field) -> DataFrame:
         return self.strategy.search(df,search_field)

class DisplayBooks: #class with static func only (no _init_ require) use only for display books
    @staticmethod
    def display_available_books(df): #display df of all available books
        sub_df = df[df['available']!=0]
        print("Displayed available books successfully")
        return sub_df

    @staticmethod
    def display_borrowed_books(df):  # display df of all available books
        sub_df = df[df['available'] == 0]
        print("Displayed borrowed books successfully")
        return sub_df

    @staticmethod
    def display_popular_books(df):# return the df that contain the most popular books
        df_sorted = df.sort_values(by="waiting_list", key=lambda col: col.apply(len))
        print("Displayed popular books successfully")
        return df_sorted.head(10)


