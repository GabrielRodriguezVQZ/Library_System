# models/book.py
# Defines the Book class (data model)

class Book:
    """Represents a library book with all its information."""

    def __init__(self, id, title, author, genre, year, status="available"):
        self.id = id
        self.title = title
        self.author = author
        self.genre = genre          # fiction / non-fiction / science / history / other
        self.year = year            # publication year
        self.status = status        # available / borrowed

    def to_dict(self):
        """Converts the Book object into a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "year": self.year,
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        """Creates a Book object from a dictionary."""
        return Book(
            id=int(data["id"]),
            title=data["title"],
            author=data["author"],
            genre=data["genre"],
            year=int(data["year"]),
            status=data["status"]
        )

    def __str__(self):
        """Returns a readable string of the book."""
        return (f"ID: {self.id} | Title: {self.title} | Author: {self.author} | "
                f"Genre: {self.genre} | Year: {self.year} | Status: {self.status}")
