"""Library management module."""
from datetime import datetime
from lib.book import BookManager

class Library:
    """Manages library operations including borrowing and reporting."""
    def __init__(self):
        self.book_manager = BookManager()
        self.users = []
        self.borrowed_books = {}  # book_isbn: (user_id, borrow_date)

    def add_user(self, user):
        """Add a user to the library."""
        self.users.append(user)

    def borrow_book(self, user_id, isbn):
        """Borrow a book if available."""
        book = self.book_manager.find_book_by_title(isbn)  # Assuming title as isbn for simplicity
        if book and book.available:
            book.available = False
            self.borrowed_books[isbn] = (user_id, datetime.now())
            return True
        return False

    def return_book(self, isbn):
        """Return a borrowed book and calculate fine."""
        if isbn in self.borrowed_books:
            user_id, borrow_date = self.borrowed_books.pop(isbn)
            book = self.book_manager.find_book_by_title(isbn)
            if book:
                book.available = True
            return self.calculate_fine(borrow_date)
        return 0

    def calculate_fine(self, borrow_date):
        """Calculate overdue fine."""
        days_overdue = (datetime.now() - borrow_date).days - 14  # 14 days loan period
        if days_overdue > 0:
            return days_overdue * 0.5  # $0.5 per day
        return 0

    def get_overdue_books(self):
        """Get list of overdue books with details."""
        overdue = []
        for isbn, (user_id, borrow_date) in self.borrowed_books.items():
            days = (datetime.now() - borrow_date).days
            if days > 14:
                book = self.book_manager.find_book_by_title(isbn)
                if book:
                    overdue.append((book, user_id, days - 14))
        return overdue

    def generate_report(self):
        """Generate a comprehensive library report."""
        report = {
            'total_books': len(self.book_manager.books),
            'available_books': sum(1 for book in self.book_manager.books if book.available),
            'total_users': len(self.users),
            'borrowed_books': len(self.borrowed_books),
            'overdue_books': len(self.get_overdue_books()),
            'total_fines': sum(self.calculate_fine(borrow_date) for _, borrow_date in self.borrowed_books.values())
        }

        # Add detailed overdue info
        overdue_details = []
        for book, user_id, days_overdue in self.get_overdue_books():
            user = next((u for u in self.users if u.user_id == user_id), None)
            if user:
                fine = days_overdue * 0.5
                overdue_details.append({
                    'book': str(book),
                    'user': user.name,
                    'days_overdue': days_overdue,
                    'fine': fine
                })

        report['overdue_details'] = overdue_details

        # Sort overdue by fine descending
        report['overdue_details'].sort(key=lambda x: x['fine'], reverse=True)

        return report

    def recursive_search(self, books, query, index=0):
        """Recursive search through books."""
        if index >= len(books):
            return []
        book = books[index]
        if query.lower() in book.title.lower() or query.lower() in book.author.lower():
            return [book] + self.recursive_search(books, query, index + 1)
        return self.recursive_search(books, query, index + 1)

    def highly_complex_analysis(self):
        """Highly complex analysis function for code complexity demonstration."""
        analysis = {}
        for book in self.book_manager.books:
            if book.available:
                for user in self.users:
                    if user.user_id % 2 == 0:
                        for isbn, (uid, date) in self.borrowed_books.items():
                            if uid == user.user_id:
                                if date.month == datetime.now().month:
                                    if book.year > 2000:
                                        analysis[book.title] = analysis.get(book.title, 0) + 1
                                        if analysis[book.title] > 5:
                                            for title, count in analysis.items():
                                                if count > 3:
                                                    # Simulate complex processing
                                                    if len(title) > 10:
                                                        analysis[title] = count * 2
        return analysis