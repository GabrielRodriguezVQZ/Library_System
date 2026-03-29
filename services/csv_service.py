# services/csv_service.py
# Handles all reading and writing to the CSV file
# Style based on: github.com/JavierArizaRiwi/python-archivos

import csv
import os
from models.book import Book

# Path to the CSV file using os.path.join (joins folder + filename safely)
DATA_FOLDER = "data"
CSV_FILE = os.path.join(DATA_FOLDER, "books.csv")

COLUMNS = ["id", "title", "author", "genre", "year", "status"]


def create_folder_if_not_exists():
    """Creates the data folder if it doesn't already exist."""
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)


def save_books_csv(books):
    """Saves the full list of Book objects to the CSV file."""
    create_folder_if_not_exists()

    # Open file in write mode ("w") — overwrites existing content
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()            # writes the column titles on the first row
        for book in books:
            writer.writerow(book.to_dict())  # writes each book as a row

    print("✅ Data saved to CSV.")


def load_books_csv():
    """Loads books from the CSV file and returns a list of Book objects."""
    books = []

    # os.path.exists checks if the file is already there
    if not os.path.exists(CSV_FILE):
        return books    # if file doesn't exist, return empty list

    # Open file in read mode ("r")
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)   # reads each row as a dictionary
        for row in reader:
            book = Book.from_dict(row)
            books.append(book)

    return books
