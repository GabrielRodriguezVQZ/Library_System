# services/json_service.py
# Handles all reading and writing to the JSON file
# Style based on: github.com/JavierArizaRiwi/python-archivos

import json
import os
from models.book import Book

# Path to the JSON file using os.path.join
DATA_FOLDER = "data"
JSON_FILE = os.path.join(DATA_FOLDER, "books.json")


def create_folder_if_not_exists():
    """Creates the data folder if it doesn't already exist."""
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)


def save_books_json(books):
    """Saves the full list of Book objects to the JSON file."""
    create_folder_if_not_exists()

    # Build a list of dictionaries from the book objects
    records = []
    for book in books:
        records.append(book.to_dict())

    # Open file in write mode ("w") and dump the list as JSON
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False → allows accents and special characters
        # indent=4 → makes the file readable and well-formatted
        json.dump(records, file, ensure_ascii=False, indent=4)

    print("✅ Data saved to JSON.")


def load_books_json():
    """Loads books from the JSON file and returns a list of Book objects."""
    books = []

    # os.path.exists checks if the file is already there
    if not os.path.exists(JSON_FILE):
        return books    # if file doesn't exist, return empty list

    # Open file in read mode ("r") and load the JSON content
    with open(JSON_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)   # returns a list of dictionaries

    for record in records:
        book = Book.from_dict(record)
        books.append(book)

    return books
