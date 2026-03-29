# services/book_service.py
# Contains all the business logic for managing books (CRUD operations)

from models.book import Book
from services.csv_service import save_books_csv
from services.json_service import save_books_json

VALID_GENRES = ["fiction", "non-fiction", "science", "history", "other"]
VALID_STATUSES = ["available", "borrowed"]


def save_all(books):
    """Saves data to both CSV and JSON at the same time."""
    save_books_csv(books)
    save_books_json(books)


def generate_id(books):
    """Generates a unique ID based on the highest existing ID."""
    if len(books) == 0:
        return 1
    highest_id = 0
    for book in books:
        if book.id > highest_id:
            highest_id = book.id
    return highest_id + 1


# ── CREATE ───────────────────────────────────────────────────────────────

def create_book(books):
    """Asks the user for data and registers a new book."""
    print("\n📖 ADD NEW BOOK")
    print("-" * 35)

    # Title
    title = input("Book title: ").strip()
    if title == "":
        print("❌ Title cannot be empty.")
        return

    # Author
    author = input("Author: ").strip()
    if author == "":
        print("❌ Author cannot be empty.")
        return

    # Genre
    print(f"Available genres: {' / '.join(VALID_GENRES)}")
    genre = input("Genre: ").strip().lower()
    if genre not in VALID_GENRES:
        print(f"❌ Invalid genre. Choose from: {', '.join(VALID_GENRES)}")
        return

    # Publication year
    try:
        year = int(input("Publication year: "))
        if year < 1000 or year > 2025:
            print("❌ Invalid year.")
            return
    except ValueError:
        print("❌ Year must be a number.")
        return

    new_book = Book(
        id=generate_id(books),
        title=title,
        author=author,
        genre=genre,
        year=year,
        status="available"
    )

    books.append(new_book)
    save_all(books)
    print(f"✅ Book '{title}' added with ID {new_book.id}.")


# ── READ ──────────────────────────────────────────────────────────────────

def list_books(books):
    """Displays all registered books in a formatted table."""
    print("\n📚 ALL BOOKS")
    print("-" * 70)

    if len(books) == 0:
        print("No books registered yet.")
        return

    print(f"{'ID':<5} {'Title':<25} {'Author':<20} {'Genre':<12} {'Year':<6} {'Status'}")
    print("-" * 70)
    for book in books:
        print(f"{book.id:<5} {book.title:<25} {book.author:<20} {book.genre:<12} {book.year:<6} {book.status}")
    print("-" * 70)
    print(f"Total: {len(books)} book(s)")


def search_book(books):
    """Searches for books by ID, title, or author."""
    print("\n🔍 SEARCH BOOK")
    print("-" * 35)
    term = input("Enter ID, title, or author to search: ").strip().lower()

    results = []
    for book in books:
        if (str(book.id) == term or
                term in book.title.lower() or
                term in book.author.lower()):
            results.append(book)

    if len(results) == 0:
        print("❌ No books found.")
        return

    print(f"\n{len(results)} result(s) found:\n")
    for book in results:
        print(f"  ID     : {book.id}")
        print(f"  Title  : {book.title}")
        print(f"  Author : {book.author}")
        print(f"  Genre  : {book.genre}")
        print(f"  Year   : {book.year}")
        print(f"  Status : {book.status}")
        print("  " + "-" * 30)


# ── UPDATE ────────────────────────────────────────────────────────────────

def update_book(books):
    """Updates a book's information by ID."""
    print("\n✏️  UPDATE BOOK")
    print("-" * 35)

    try:
        search_id = int(input("Book ID to update: "))
    except ValueError:
        print("❌ ID must be a number.")
        return

    found = None
    for book in books:
        if book.id == search_id:
            found = book
            break

    if found is None:
        print("❌ No book found with that ID.")
        return

    print(f"\nEditing: '{found.title}'  (leave blank to keep current value)\n")

    new_title = input(f"Title [{found.title}]: ").strip()
    if new_title != "":
        found.title = new_title

    new_author = input(f"Author [{found.author}]: ").strip()
    if new_author != "":
        found.author = new_author

    print(f"Available genres: {' / '.join(VALID_GENRES)}")
    new_genre = input(f"Genre [{found.genre}]: ").strip().lower()
    if new_genre != "":
        if new_genre in VALID_GENRES:
            found.genre = new_genre
        else:
            print("⚠️  Invalid genre, keeping previous value.")

    new_year = input(f"Year [{found.year}]: ").strip()
    if new_year != "":
        try:
            year_int = int(new_year)
            if 1000 <= year_int <= 2025:
                found.year = year_int
            else:
                print("⚠️  Invalid year, keeping previous value.")
        except ValueError:
            print("⚠️  Year must be a number, keeping previous value.")

    print(f"Available statuses: {' / '.join(VALID_STATUSES)}")
    new_status = input(f"Status [{found.status}]: ").strip().lower()
    if new_status != "":
        if new_status in VALID_STATUSES:
            found.status = new_status
        else:
            print("⚠️  Invalid status, keeping previous value.")

    save_all(books)
    print("✅ Book updated successfully.")


# ── DELETE ────────────────────────────────────────────────────────────────

def delete_book(books):
    """Deletes a book by ID after confirmation."""
    print("\n🗑️  DELETE BOOK")
    print("-" * 35)

    try:
        delete_id = int(input("Book ID to delete: "))
    except ValueError:
        print("❌ ID must be a number.")
        return

    found = None
    for book in books:
        if book.id == delete_id:
            found = book
            break

    if found is None:
        print("❌ No book found with that ID.")
        return

    confirm = input(f"Delete '{found.title}'? (y/n): ").strip().lower()
    if confirm == "y":
        books.remove(found)
        save_all(books)
        print("✅ Book deleted successfully.")
    else:
        print("Operation cancelled.")
