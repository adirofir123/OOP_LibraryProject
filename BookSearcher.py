class BookSearcher:
    @staticmethod
    def search(df, query, search_type):
        results = []
        query = query.lower()
        if search_type == 'name':
            results = df[df['title'].str.contains(query, case=False, na=False)]

        elif search_type == 'author':
            results = df[df['author'].str.contains(query, case=False, na=False)]

        elif search_type == 'genre':
            results = df[df['genre'].str.contains(query, case=False, na=False)]

        elif search_type == 'year':
            results = df[df['year'].astype(str).str.contains(query, case=False, na=False)]

        return results
