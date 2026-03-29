# reports/report_service.py
# Generates summary reports and statistics about the library books

def show_summary(books):
    """Prints a general summary of all books in the library."""
    print("\n📊 LIBRARY REPORT - BOOK SUMMARY")
    print("=" * 42)

    total = len(books)

    if total == 0:
        print("No data available.")
        return

    # Count by status
    available = 0
    borrowed = 0
    for book in books:
        if book.status == "available":
            available += 1
        else:
            borrowed += 1

    # Count by genre
    genre_counts = {}
    for book in books:
        genre = book.genre
        if genre in genre_counts:
            genre_counts[genre] += 1
        else:
            genre_counts[genre] = 1

    # Oldest and newest book
    oldest = books[0]
    newest = books[0]
    for book in books:
        if book.year < oldest.year:
            oldest = book
        if book.year > newest.year:
            newest = book

    # Average publication year
    total_years = 0
    for book in books:
        total_years += book.year
    avg_year = total_years / total

    print(f"  Total books     : {total}")
    print(f"  Available       : {available}")
    print(f"  Borrowed        : {borrowed}")
    print(f"  Avg. pub. year  : {avg_year:.0f}")
    print(f"  Oldest book     : {oldest.title} ({oldest.year})")
    print(f"  Newest book     : {newest.title} ({newest.year})")
    print()
    print("  Books by genre:")
    for genre, count in genre_counts.items():
        print(f"    - {genre:<12}: {count}")
    print("=" * 42)
