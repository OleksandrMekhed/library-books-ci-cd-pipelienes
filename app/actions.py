from app.library import Book, Library


def print_book(book: Book) -> None:
    status = "Available" if book.is_available else "Borrowed"
    print("--- BOOK ---\n")
    print(f"ID: {book.book_id}")
    print(f"Title: {book.title}")
    print(f"Author: {book.author}")
    print(f"Year: {book.year}")
    print(f"Status: {status}")


def show_books(library: Library) -> None:
    books = library.list_books()
    if not books:
        print("No books yet")
        return
    for book in books:
        print_book(book)


def ask_book_id() -> int | None:
    number = input("Enter book ID: ")
    try:
        return int(number)
    except ValueError:
        print("ID must be a number")
        return None


def show_one_book(library: Library) -> None:
    book_id = ask_book_id()
    if book_id is None:
        return
    book = library.get_book(book_id)
    if book is None:
        print("Book not found")
    else:
        print_book(book)


def find_books_menu(library: Library) -> None:
    text = input("Enter text to search: ")
    try:
        books = library.find_books(text)
    except ValueError as error:
        print(error)
        return
    if not books:
        print("No books found")
    else:
        for book in books:
            print_book(book)


def borrow_book_menu(library: Library) -> None:
    book_id = ask_book_id()
    if book_id is None:
        return
    borrowed = library.borrow_book(book_id)
    if borrowed:
        print("Book borrowed")
        return
    book = library.get_book(book_id)
    if book is None:
        print("Book not found")
    else:
        print("Book is already borrowed")


def return_book_menu(library: Library) -> None:
    book_id = ask_book_id()
    if book_id is None:
        return
    returned = library.return_book(book_id)
    if returned:
        print("Book returned")
        return
    book = library.get_book(book_id)
    if book is None:
        print("Book not found")
    else:
        print("Book is already returned")


def add_book_menu(library: Library) -> None:
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    try:
        year = int(input("Enter book year: "))
    except ValueError:
        print("Year must be a number")
        return
    try:
        book_id = library.add_book(title, author, year)
    except ValueError as error:
        print(error)
        return
    print(f"Book added with ID: {book_id}")


def delete_book_menu(library: Library) -> None:
    book_id = ask_book_id()
    if book_id is None:
        print("Book ID not found")
        return

    book = library.get_book(book_id)
    if book is None:
        print("Book not found")
        return
    else:
        print_book(book)
    print("Are you sure you want to delete this book? (y/n)")
    choice = input("Enter your choice: ").strip()
    if choice == "y":
        deleted = library.delete_book(book_id)
        if deleted:
            print("Book deleted")
        else:
            print("Book is borrowed, cannot delete")
    else:
        print("Book did not delete")
