# main.py
# Entry point of the Library Management System

from services.csv_service import load_books_csv
from services.book_service import (
    create_book,
    list_books,
    search_book,
    update_book,
    delete_book
)
from reports.report_service import show_summary


def show_menu():
    """Displays the main menu."""
    print("\n" + "=" * 44)
    print("   📚  LIBRARY BOOK MANAGEMENT SYSTEM")
    print("=" * 44)
    print("  1. Add new book")
    print("  2. List all books")
    print("  3. Search book")
    print("  4. Update book")
    print("  5. Delete book")
    print("  6. View report / summary")
    print("  7. Exit")
    print("=" * 44)


def main():
    """Main function — loads data and runs the menu loop."""
    print("📚 Welcome to the Library Management System")
    print("Loading data...")

    # Load existing books from CSV on startup
    books = load_books_csv()
    print(f"✅ {len(books)} book(s) loaded.\n")

    while True:
        show_menu()
        option = input("Select an option (1-7): ").strip()

        if option == "1":
            create_book(books)
        elif option == "2":
            list_books(books)
        elif option == "3":
            search_book(books)
        elif option == "4":
            update_book(books)
        elif option == "5":
            delete_book(books)
        elif option == "6":
            show_summary(books)
        elif option == "7":
            print("\n👋 Goodbye! All data has been saved.")
            break
        else:
            print("❌ Invalid option. Please choose between 1 and 7.")


# Entry point
if __name__ == "__main__":
    main()
