class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        return f"{self.title} by {self.author} ({'Available' if self.available else 'Borrowed'})"


class Library:
    total_books = 0   

    def __init__(self):
        self.books = []

    def add(self, book):
        if book in self.books:
            print("The book is already in the library.")
        else:
            self.books.append(book)
            Library.total_books += 1
            print("The book was successfully added.")

    def remove(self, book):
        if book in self.books:
            self.books.remove(book)
            Library.total_books -= 1
            print("The book has been removed.")
        else:
            print("The book is not in the library.")

    def search_by_title(self, title):
        results = [b for b in self.books if b.title.lower() == title.lower()]
        return results

    def search_by_author(self, author):
        results = [b for b in self.books if b.author.lower() == author.lower()]
        return results

    def list_available_books(self):
        return [b for b in self.books if b.available]

# Implement a Library class that manages multiple Book objects:
# • Methods to add and remove books from the collection
# • Search functionality to find books by title or author
# • Method to list all available books
# • Track the total number of books in the library using a class variable