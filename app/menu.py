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


def run_menu():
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
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Unknown option, try again")
