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


def run_menu() -> None:
    library = Library()
    while True:
        print("*" * 30)
        print("--- LIBRARY MENU ---")
        print("1. Show Books")
        print("2. Show One Book")
        print("3. Find Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Add Book")
        print("7. Remove Book")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            show_books(library)
        elif choice == "2":
            show_one_book(library)
        elif choice == "3":
            find_books_menu(library)
        elif choice == "4":
            borrow_book_menu(library)
        elif choice == "5":
            return_book_menu(library)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Unknown option, try again")
