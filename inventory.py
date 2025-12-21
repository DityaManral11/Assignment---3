import json
from pathlib import Path
from .book import Book
import logging

logging.basicConfig(filename="library.log", level=logging.INFO,
                    format="%(asctime)s:%(levelname)s:%(message)s")

class LibraryInventory:
    def __init__(self, file_path="catalog.json"):
        self.file_path = Path(file_path)
        self.books = []
        self.load_data()

    def add_book(self, book):
        self.books.append(book)
        self.save_data()
        logging.info(f"Book added: {book.title}")

    def display_all(self):
        for book in self.books:
            print(book)

    def search_by_title(self, title):
        return [b for b in self.books if title.lower() in b.title.lower()]

    def search_by_isbn(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def save_data(self):
        try:
            data = [book.to_dict() for book in self.books]
            with open(self.file_path, "w") as f:
                json.dump(data, f, indent=4)
            logging.info("Catalog saved successfully")

        except Exception as e:
            logging.error(f"Error saving file: {e}")

    def load_data(self):
        try:
            if self.file_path.exists():
                with open(self.file_path, "r") as f:
                    data = json.load(f)
                    for item in data:
                        self.books.append(Book(item['title'], item['author'], item['isbn'], item['status']))
            else:
                self.save_data()
        except Exception as e:
            logging.error(f"Error loading file: {e}")
