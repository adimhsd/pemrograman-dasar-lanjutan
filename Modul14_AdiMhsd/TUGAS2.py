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

    @classmethod
    def add_book_interactive(cls):
        # Get user input for book details
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        isbn = input("Enter book ISBN (13 digits): ")

        # Validate ISBN before creating Book object
        if Book.validate_isbn(isbn):
            new_book = Book(title, author, isbn)
            cls.add_book(new_book)
        else:
            print("Invalid ISBN. Please try again.")


# Penggunaan
library = Library("City Library")

Library.display_books()  # Display initial books (if any)

while True:
    print("\nMenu:")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Display Books")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        library.add_book_interactive()  # Interactive book adding
    elif choice == "2":
        search_term = input("Enter search term (title or ISBN): ")
        search_result = Library.search_book(search_term)
        if search_result:
            print(f"Book found: {search_result.title} by {search_result.author}")
        else:
            print("Book not found.")
    elif choice == "3":
        library.display_books()
    elif choice == "4":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please try again.")
