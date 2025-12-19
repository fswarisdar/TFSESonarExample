class Book:
    """Represents a book in the library."""
    def __init__(self, title, author, isbn, year):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.available = True

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"

class BookManager:
    """Manages a collection of books."""
    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a book to the collection."""
        self.books.append(book)

    def find_book_by_title(self, title):
        """Find a book by exact title match."""
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def find_books_by_author(self, author):
        """Find all books by an author."""
        return [book for book in self.books if book.author.lower() == author.lower()]

    def complex_search(self, query):
        """Search books by title, author, or year."""
        results = []
        query_lower = query.lower()
        for book in self.books:
            if (query_lower in book.title.lower() or
                query_lower in book.author.lower() or
                query_lower in str(book.year)):
                results.append(book)
        return results

    def advanced_filter(self, criteria):
        """Filter books based on multiple criteria."""
        filtered = []
        for book in self.books:
            match = True
            if 'title' in criteria:
                if criteria['title'].lower() not in book.title.lower():
                    match = False
            if 'author' in criteria:
                if criteria['author'].lower() not in book.author.lower():
                    match = False
            if 'year_from' in criteria:
                if book.year < criteria['year_from']:
                    match = False
            if 'year_to' in criteria:
                if book.year > criteria['year_to']:
                    match = False
            if match:
                filtered.append(book)
        return filtered