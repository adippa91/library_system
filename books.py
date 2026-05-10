from Library import Library, Book
library = Library()
while True:
    try:
        obj = int(input("Welcome to The Library\n"
                    "What would you like to do?\n"
                    "1)Add a book\n"
                    "2)Remove a book\n"
                    "3)Search a book\n"
                    "4)Search books by an author\n"
                    "5)List all books\n"
                    "6)Exit\n"
                    ""))
    except ValueError:
        print("Please enter a valid option")
        continue
    if obj == 1:
        new_book = Book(input("Book title: "),input("Author: "), int(input("Pages: ")) )
        library.add_book(new_book)
        print(f"{new_book.title} has been added to the library")
        continue
    elif obj == 2:
        del_book = input("Enter a book to delete: ")
        book_to_remove = library.search_book(del_book)
        if book_to_remove :
            library.remove_book(book_to_remove)
            print(f"{del_book} has been removed from the library")
        else:
            print("Book not found")
        continue
    elif obj == 3:
        book_name = input("Book title: ")
        library.search_book(book_name)
        continue
    elif obj == 4:
        book_author = input("Author: ")
        library.search_author(book_author)
        continue
    elif obj == 5:
        library.list_books()
        continue
    elif obj == 6:
        break