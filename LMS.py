from datetime import datetime, timedelta

# -------------------- Book Class --------------------
class Book:
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity

    def display_info(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Available: {self.quantity}")

    def update_quantity(self, amount):
        self.quantity += amount


# -------------------- Member Class --------------------
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = {}  # book_id : due_date

    def borrow_book(self, book_id, due_date):
        self.borrowed_books[book_id] = due_date

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            return self.borrowed_books.pop(book_id)
        return None

    def view_borrowed_books(self):
        if not self.borrowed_books:
            print("No books borrowed.")
        else:
            for book_id, due_date in self.borrowed_books.items():
                print(f"Book ID: {book_id}, Due Date: {due_date}")


# -------------------- Library Class --------------------
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.fine_per_day = 2  # ₹2 per day

    # -------- Book Management --------
    def add_book(self, book):
        self.books[book.book_id] = book
        print("Book added successfully.")

    def remove_book(self, book_id):
        if book_id in self.books:
            del self.books[book_id]
            print("Book removed.")
        else:
            print("Book not found.")

    def search_book(self, keyword):
        found = False
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                book.display_info()
                found = True
        if not found:
            print("No matching books found.")

    # -------- Member Management --------
    def add_member(self, member):
        self.members[member.member_id] = member
        print("Member added successfully.")

    # -------- Issue Book --------
    def issue_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Member not found.")
            return

        if book_id not in self.books:
            print("Book not found.")
            return

        book = self.books[book_id]

        if book.quantity <= 0:
            print("Book not available.")
            return

        due_date = datetime.now() + timedelta(days=7)
        self.members[member_id].borrow_book(book_id, due_date)
        book.update_quantity(-1)

        print(f"Book issued successfully. Due date: {due_date.date()}")

    # -------- Return Book --------
    def return_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Member not found.")
            return

        member = self.members[member_id]
        due_date = member.return_book(book_id)

        if due_date is None:
            print("This book was not borrowed.")
            return

        self.books[book_id].update_quantity(1)

        fine = self.calculate_fine(due_date)
        if fine > 0:
            print(f"Book returned late. Fine: ₹{fine}")
        else:
            print("Book returned on time. No fine.")

    # -------- Fine Calculation --------
    def calculate_fine(self, due_date):
        today = datetime.now()
        if today > due_date:
            late_days = (today - due_date).days
            return late_days * self.fine_per_day
        return 0


# -------------------- Main Program --------------------
def main():
    library = Library()

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter book ID: ")
            title = input("Enter title: ")
            author = input("Enter author: ")
            quantity = int(input("Enter quantity: "))
            book = Book(book_id, title, author, quantity)
            library.add_book(book)

        elif choice == "2":
            member_id = input("Enter member ID: ")
            name = input("Enter name: ")
            member = Member(member_id, name)
            library.add_member(member)

        elif choice == "3":
            keyword = input("Enter title/author to search: ")
            library.search_book(keyword)

        elif choice == "4":
            member_id = input("Enter member ID: ")
            book_id = input("Enter book ID: ")
            library.issue_book(member_id, book_id)

        elif choice == "5":
            member_id = input("Enter member ID: ")
            book_id = input("Enter book ID: ")
            library.return_book(member_id, book_id)

        elif choice == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")


# Run program
if __name__ == "__main__":
    main()