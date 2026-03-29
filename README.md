# 📚 Library Book Management System

A console-based book management system for a library, built with Python. It allows you to register, search, update, and delete books, with automatic data persistence using both CSV and JSON files.

---

## 📁 Project Structure

```
library_management_system/
│
├── main.py                  # Entry point — runs the main menu loop
│
├── data/
│   ├── books.csv            # Auto-generated file where book data is stored (table format)
│   └── books.json           # Auto-generated file where book data is stored (JSON format)
│
├── models/
│   └── book.py              # Book class (data model)
│
├── services/
│   ├── book_service.py      # Business logic — CRUD operations
│   ├── csv_service.py       # Data persistence — read/write CSV file
│   └── json_service.py      # Data persistence — read/write JSON file
│
└── reports/
    └── report_service.py    # Statistics and summary reports
```

---

## ⚙️ Requirements

- Python 3.x
- No external libraries required — uses only Python built-in modules (`csv`, `json`, `os`)

---

## ▶️ How to Run

Navigate into the project folder and run:

```bash
python main.py
```

The program will automatically load any existing book data from the CSV file on startup.

---

## 📋 Features

| Option | Feature             | Description                                        |
|--------|---------------------|----------------------------------------------------|
| 1      | Add new book        | Registers a new book with all its information      |
| 2      | List all books      | Displays a formatted table of all books            |
| 3      | Search book         | Finds a book by ID, title, or author               |
| 4      | Update book         | Edits an existing book's information               |
| 5      | Delete book         | Removes a book after confirmation                  |
| 6      | View report         | Shows statistics and a general summary             |
| 7      | Exit                | Closes the program                                 |

---

## 🗂️ Book Data Fields

Each book record contains the following fields:

| Field    | Type    | Description                                                              |
|----------|---------|--------------------------------------------------------------------------|
| `id`     | Integer | Unique auto-generated identifier                                         |
| `title`  | String  | Title of the book                                                        |
| `author` | String  | Full name of the author                                                  |
| `genre`  | String  | Genre: `fiction`, `non-fiction`, `science`, `history`, `other`           |
| `year`   | Integer | Publication year (1000–2025)                                             |
| `status` | String  | Current status: `available` or `borrowed`                                |

---

## 💾 Data Persistence

Book data is saved automatically to **both** `data/books.csv` and `data/books.json` every time a change is made (add, update, or delete). When the program starts, it loads all existing data from the CSV file, so no information is lost between sessions.

### Difference between CSV and JSON

| Format | Description                                                       |
|--------|-------------------------------------------------------------------|
| CSV    | Stores data as rows and columns — similar to a spreadsheet        |
| JSON   | Stores data as structured text — easier to read and more flexible |

---

## 📊 Report Summary

The report (option 6) displays:

- Total number of registered books
- Number of available vs borrowed books
- Average publication year
- Oldest and newest book in the library
- Number of books per genre

---

## 🗂️ Module Responsibilities

| File                        | Responsibility                                              |
|-----------------------------|-------------------------------------------------------------|
| `main.py`                   | Menu loop, user interaction, program entry point            |
| `models/book.py`            | Book class with `to_dict()` and `from_dict()` methods       |
| `services/book_service.py`  | All CRUD functions with input validation                    |
| `services/csv_service.py`   | Open, read, and write the CSV file using `csv.DictWriter`   |
| `services/json_service.py`  | Open, read, and write the JSON file using `json.dump/load`  |
| `reports/report_service.py` | Generate and print statistics from the book list            |

---

## ✅ Validations

The system includes basic input validation for all operations:

- Title and author cannot be empty
- Genre must be one of the accepted values
- Publication year must be a number between 1000 and 2025
- Status must be `available` or `borrowed`
- ID must be a valid integer when searching, updating, or deleting
- All errors are handled with `try/except` to prevent crashes

---

## 👨‍💻 Author

Developed as part of a Python performance evaluation project.
