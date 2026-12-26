from app.actions import (
    add_book_menu,
    borrow_book_menu,
    delete_book_menu,
    find_books_menu,
    return_book_menu,
    show_books,
    show_one_book,
)
from app.library import Library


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
        elif choice == "6":
            add_book_menu(library)
        elif choice == "7":
            delete_book_menu(library)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Unknown option, try again")
