from abc import ABC, abstractmethod


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


class LibraryInterface(ABC):
    @abstractmethod
    def add(self, book: Book):
        pass

    @abstractmethod
    def remove(self, title: str):
        pass

    @abstractmethod
    def get_all(self):
        pass


class Library(LibraryInterface):
    def __init__(self):
        self._books = []

    def add(self, book: Book):
        self._books.append(book)

    def remove(self, title: str):
        self._books = [b for b in self._books if b.title != title]

    def get_all(self):
        return self._books


class LibraryManager:
    def __init__(self, library: LibraryInterface):
        self.library = library

    def add_book(self, title, author, year):
        new_book = Book(title, author, year)
        self.library.add(new_book)

    def remove_book(self, title):
        self.library.remove(title)

    def show_books(self):
        books = self.library.get_all()
        if not books:
            print("Library is empty.")
        for book in books:
            print(f"Title: {book.title}, Author: {book.author}, Year: {book.year}")

def main():
    library = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                year = input("Enter book year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                manager.show_books()
            case "exit":
                break
            case _:
                print("Invalid command. Please try again.")

if __name__ == "__main__":
    main()