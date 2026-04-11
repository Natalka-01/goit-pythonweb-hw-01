import logging
from abc import ABC, abstractmethod
from typing import List

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Book:
    """Class representing a book in the library."""
    
    def __init__(self, title: str, author: str, year: str) -> None:
        """
        Initialize a book.
        
        Args:
            title: Book title
            author: Book author
            year: Publication year
        """
        self.title: str = title
        self.author: str = author
        self.year: str = year
    
    def __repr__(self) -> str:
        return f"Book(title='{self.title}', author='{self.author}', year='{self.year}')"


class LibraryInterface(ABC):
    """Interface for library operations (ISP)."""
    
    @abstractmethod
    def add(self, book: Book) -> None:
        """Add a book to the library."""
        pass

    @abstractmethod
    def remove(self, title: str) -> bool:
        """Remove a book by title. Returns True if removed, False if not found."""
        pass

    @abstractmethod
    def get_all(self) -> List[Book]:
        """Get all books."""
        pass
    
    @abstractmethod
    def get_by_title(self, title: str) -> Book | None:
        """Get a book by title."""
        pass


class Library(LibraryInterface):
    """Base library implementation (OCP)."""
    
    def __init__(self) -> None:
        """Initialize a library with an empty book list."""
        self._books: List[Book] = []
        logger.info("Library initialized")

    def add(self, book: Book) -> None:
        """
        Add a book to the library.
        
        Args:
            book: Book to be added
        """
        self._books.append(book)
        logger.info(f"Book added: {book}")

    def remove(self, title: str) -> bool:
        """
        Remove a book by title.
        
        Args:
            title: Title of the book to remove
            
        Returns:
            True if book was removed, False if not found
        """
        initial_count: int = len(self._books)
        self._books = [b for b in self._books if b.title != title]
        
        if len(self._books) < initial_count:
            logger.info(f"Book removed: {title}")
            return True
        else:
            logger.warning(f"Book not found: {title}")
            return False

    def get_all(self) -> List[Book]:
        """
        Get all books.
        
        Returns:
            A copy of all books in the library
        """
        return self._books.copy()
    
    def get_by_title(self, title: str) -> Book | None:
        """
        Get a book by title.
        
        Args:
            title: Book title
            
        Returns:
            Book object if found, None otherwise
        """
        for book in self._books:
            if book.title == title:
                return book
        return None


class LibraryManager:
    """
    Manager for library operations (DIP).
    Responsible for user interaction and library management.
    """
    
    def __init__(self, library: LibraryInterface) -> None:
        """
        Initialize the manager.
        
        Args:
            library: Object implementing LibraryInterface
        """
        self.library: LibraryInterface = library
        logger.info("Library manager initialized")

    def add_book(self, title: str, author: str, year: str) -> None:
        """
        Add a new book to the library.
        
        Args:
            title: Book title
            author: Book author
            year: Publication year
        """
        new_book: Book = Book(title, author, year)
        self.library.add(new_book)

    def remove_book(self, title: str) -> None:
        """
        Remove a book from the library by title.
        
        Args:
            title: Title of the book to remove
        """
        self.library.remove(title)

    def show_books(self) -> None:
        """Display all books in the library."""
        books: List[Book] = self.library.get_all()
        if not books:
            logger.info("Library is empty")
        else:
            logger.info(f"Total books in library: {len(books)}")
            for idx, book in enumerate(books, start=1):
                logger.info(f"{idx}. Title: {book.title}, Author: {book.author}, Year: {book.year}")


def main() -> None:
    """Main function. Command shell for library management."""
    library: LibraryInterface = Library()
    manager: LibraryManager = LibraryManager(library)
    
    logger.info("=" * 50)
    logger.info("Library management program started")
    logger.info("=" * 50)

    while True:
        command: str = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title: str = input("Enter book title: ").strip()
                author: str = input("Enter book author: ").strip()
                year: str = input("Enter publication year: ").strip()
                
                if title and author and year:
                    manager.add_book(title, author, year)
                else:
                    logger.warning("Error: All fields are required")
                    
            case "remove":
                title: str = input("Enter book title to remove: ").strip()
                if title:
                    manager.remove_book(title)
                else:
                    logger.warning("Error: Book title cannot be empty")
                    
            case "show":
                manager.show_books()
                
            case "exit":
                logger.info("Program terminated")
                break
                
            case _:
                logger.warning(f"Unknown command: {command}")

if __name__ == "__main__":
    main()