class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def remove_book(self, book):
        self.books.remove(book)
    def list_books(self):
        for i, book in enumerate(self.books, start=1):
            print(f"The books that are currently listed are {i}. {book.title} written by {book.author} which has {book.pages}")
    def search_book(self, title):
        for book in self.books:
            if title.lower() == book.title.lower():
                print(f"{book.title.title()} written by {book.author.title()} which has {book.pages} pages")
                return book
    def search_author(self, author):
        results = []
        for i , book in enumerate(self.books, start = 1):
            if author.lower() == book.author.lower():
                print(f"The Book writen by {book.author.title()} are {i} {book.title.title()} which has {book.pages} pages.")
                results.append(book)
        return results