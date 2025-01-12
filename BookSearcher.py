class BookSearcher:
    @staticmethod
    def search(books, query, search_type):
        results = []
        for book in books:
            if search_type == 'name' and query.lower() in book.title.lower():
                results.append(book)
            elif search_type == 'author' and query.lower() in book.author.lower():
                results.append(book)
            elif search_type == 'genre' and query.lower() in book.genre.lower():
                results.append(book)
        return results
