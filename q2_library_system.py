# q2_library_system.py

# Add a new book
def add_book(catalog, book_id, title, author, year):

    catalog[book_id] = (title, author, year)

    print(title, "added successfully")


# Borrow a book
def borrow_book(catalog, borrowed_books, book_id):

    # Check if book exists
    if book_id in catalog:

        # Check if already borrowed
        if book_id not in borrowed_books:

            borrowed_books.append(book_id)

            print("Book borrowed successfully")

        else:
            print("Sorry, book already borrowed")

    else:
        print("Book not found")


# Return a book
def return_book(borrowed_books, book_id):

    if book_id in borrowed_books:

        borrowed_books.remove(book_id)

        print("Book returned successfully")

    else:
        print("This book was not borrowed")


# Register a member
def register_member(members, member_id):

    if member_id not in members:

        members.add(member_id)

        print("Member registered:", member_id)

    else:
        # Duplicate ignored
        pass


# Show available books
def show_available(catalog, borrowed_books):

    print("\nAvailable Books:\n")

    for book_id in catalog:

        if book_id not in borrowed_books:

            book = catalog[book_id]

            print("Book ID :", book_id)
            print("Title   :", book[0])
            print("Author  :", book[1])
            print("Year    :", book[2])

            print()


# Main program
def main():

    # Dictionary for books
    catalog = {}

    # List for borrowed books
    borrowed_books = []

    # Set for members
    members = set()

    # Add Telugu books
    add_book(catalog, 1, "Mahaprasthanam", "Sri Sri", 1950)
    add_book(catalog, 2, "Veyi Padagalu", "Viswanatha Satyanarayana", 1934)
    add_book(catalog, 3, "Kanyasulkam", "Gurajada Apparao", 1892)
    add_book(catalog, 4, "Amma", "Ranganayakamma", 1960)

    print()

    # Register members
    register_member(members, 101)
    register_member(members, 102)
    register_member(members, 103)

    # Duplicate member
    register_member(members, 101)

    print("Members:", members)

    print()

    # Borrow books
    borrow_book(catalog, borrowed_books, 1)
    borrow_book(catalog, borrowed_books, 3)

    print()

    # Return one book
    return_book(borrowed_books, 1)

    print()

    # Show available books
    show_available(catalog, borrowed_books)


# Start program
main()