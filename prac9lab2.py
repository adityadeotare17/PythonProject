class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False


class Member:
    def __init__(self, name):
        self.name = name
        self.books = []


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")
        self.books.append(Book(title, author))
        print("Book added successfully!")

    def add_member(self):
        name = input("Enter member name: ")
        self.members.append(Member(name))
        print("Member added successfully!")

    def issue_book(self):
        title = input("Enter book title to issue: ")
        member_name = input("Enter member name: ")

        for book in self.books:
            if book.title == title and not book.is_issued:
                for member in self.members:
                    if member.name == member_name:
                        book.is_issued = True
                        member.books.append(book)
                        print("Book issued successfully!")
                        return
        print("Book not available!")

    def return_book(self):
        title = input("Enter book title to return: ")
        for book in self.books:
            if book.title == title and book.is_issued:
                book.is_issued = False
                print("Book returned successfully!")
                return
        print("Book not found!")

    def display_books(self):
        print("\n--- Book List ---")
        for book in self.books:
            status = "Issued" if book.is_issued else "Available"
            print(book.title, "-", book.author, "-", status)


# Menu-driven system
lib = Library()

while True:
    print("\n1. Add Book")
    print("2. Add Member")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        lib.add_book()
    elif choice == "2":
        lib.add_member()
    elif choice == "3":
        lib.issue_book()
    elif choice == "4":
        lib.return_book()
    elif choice == "5":
        lib.display_books()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")