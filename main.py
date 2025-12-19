from lib.library import Library
from lib.book import Book
from lib.user import User

def main():
    library = Library()

    # Add some books
    books = [
        Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5", 1925),
        Book("To Kill a Mockingbird", "Harper Lee", "978-0-06-112008-4", 1960),
        Book("1984", "George Orwell", "978-0-452-28423-4", 1949),
        Book("Pride and Prejudice", "Jane Austen", "978-0-14-143951-8", 1813),
        Book("The Catcher in the Rye", "J.D. Salinger", "978-0-316-76948-0", 1951)
    ]
    for book in books:
        library.book_manager.add_book(book)

    # Add users
    users = [
        User(1, "Alice Johnson", "alice@example.com"),
        User(2, "Bob Smith", "bob@example.com"),
        User(3, "Charlie Brown", "charlie@example.com")
    ]
    for user in users:
        library.add_user(user)

    # Simulate borrowing
    library.borrow_book(1, "1984")
    library.borrow_book(2, "The Great Gatsby")

    # Print report
    report = library.generate_report()
    print("Library Report:")
    for key, value in report.items():
        if key != 'overdue_details':
            print(f"{key}: {value}")
    if report['overdue_details']:
        print("Overdue Details:")
        for detail in report['overdue_details']:
            print(f"  {detail['book']} - {detail['user']} - ${detail['fine']}")

if __name__ == "__main__":
    main()