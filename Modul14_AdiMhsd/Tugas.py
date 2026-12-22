class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    @staticmethod
    def validate_isbn(isbn):
        return len(isbn) == 13 and isbn.isdigit()

class Library:
    name = "Default Library"
    books = []

    def __init__(self, name):
        self.name = name
        type(self).name = name

    @classmethod
    def add_book(cls, book):
        if Book.validate_isbn(book.isbn):
            cls.books.append(book)
            print(f"Book '{book.title}' added to the library.")
        else:
            print("Invalid ISBN. Book not added.")

    @staticmethod
    def search_book(query):
        for book in Library.books:
            if query.lower() in book.title.lower() or query == book.isbn:
                return book
        return None

    @classmethod
    def display_books(cls):
        print(f"Books in {cls.name}:")
        for book in cls.books:
            print(f"- {book.title} by {book.author} (ISBN: {book.isbn})")

# Penggunaan
library = Library("City Library")

book1 = Book("Python Basics", "John Smith", "9780123456789")
book2 = Book("Data Structures", "Jane Doe", "9789876543210")

Library.add_book(book1)
Library.add_book(book2)

Library.display_books()

search_result = Library.search_book("Python")
if search_result:
    print(f"Book found: {search_result.title} by {search_result.author}")
else:
    print("Book not found.")

# Mencoba menambahkan buku dengan ISBN tidak valid
invalid_book = Book("Invalid Book", "Unknown", "123")
Library.add_book(invalid_book)
