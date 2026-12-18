# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 3, Q : 3.3

# Class 1: Book
class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN!")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 10


# Class 2: Member
class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []
        self.fine = 0


# Class 3: Library
class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.history = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def search(self, keyword):
        for b in self.books:
            if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower():
                print(b.title, b.author, b.available)

    def issue(self, member, book):
        if not book.available:
            print("Book unavailable!")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached!")
        else:
            member.borrowed.append(book)
            book.available = False
            self.history.append("Issued: " + book.title)
            print("Book issued!")

    def return_book(self, member, book, late_days):
        if book not in member.borrowed:
            print("Book not borrowed!")
        else:
            fine = max(0, late_days) * 5
            member.fine += fine
            member.borrowed.remove(book)
            book.available = True
            self.history.append("Returned: " + book.title)
            print("Fine:", fine)


# Main Program
library = Library()

b1 = Book("1234567890", "Python", "John")
b2 = Book("1234567891", "Java", "James")

library.add_book(b1)
library.add_book(b2)

member = Member("Kishlay")

while True:
    print("\n1.Search  2.Issue  3.Return  4.History  5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        library.search(input("Enter title/author: "))

    elif choice == "2":
        isbn = input("Enter ISBN: ")
        book = next((b for b in library.books if b.isbn == isbn), None)

        if book:
            library.issue(member, book)
        else:
            print("Book not found!")

    elif choice == "3":
        isbn = input("Enter ISBN: ")
        book = next((b for b in library.books if b.isbn == isbn), None)

        if book:
            library.return_book(member, book, int(input("Late days: ")))
        else:
            print("Book not found!")

    elif choice == "4":
        print(library.history)
        print("Total Fine:", member.fine)

    elif choice == "5":
        break

    else:
        print("Invalid choice!")
