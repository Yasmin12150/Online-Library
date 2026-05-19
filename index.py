library = []

# Add Book
def add_book():

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "title": title,
        "author": author,
        "issued": False
    }

    library.append(book)

    print("Book Added Successfully!\n")


# View Books
def view_books():

    if len(library) == 0:
        print("No Books Available\n")

    else:

        print("\nLibrary Books")

        for i, book in enumerate(library, start=1):

            status = "Issued" if book["issued"] else "Available"

            print(f"\nBook {i}")
            print("Title :", book["title"])
            print("Author :", book["author"])
            print("Status :", status)


# Issue Book
def issue_book():

    title = input("Enter Book Title to Issue: ")

    for book in library:

        if book["title"].lower() == title.lower():

            if not book["issued"]:

                book["issued"] = True
                print("Book Issued Successfully!\n")

            else:
                print("Book Already Issued\n")

            return

    print("Book Not Found\n")


# Return Book
def return_book():

    title = input("Enter Book Title to Return: ")

    for book in library:

        if book["title"].lower() == title.lower():

            if book["issued"]:

                book["issued"] = False
                print("Book Returned Successfully!\n")

            else:
                print("Book Was Not Issued\n")

            return

    print("Book Not Found\n")


# Search Book
def search_book():

    title = input("Enter Book Title to Search: ")

    found = False

    for book in library:

        if book["title"].lower() == title.lower():

            status = "Issued" if book["issued"] else "Available"

            print("\nBook Found")
            print("Title :", book["title"])
            print("Author :", book["author"])
            print("Status :", status)

            found = True
            break

    if not found:
        print("Book Not Found\n")


# Main Program
while True:

    print("\n===== Online Library Management System =====")

    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == '1':
        add_book()

    elif choice == '2':
        view_books()

    elif choice == '3':
        issue_book()

    elif choice == '4':
        return_book()

    elif choice == '5':
        search_book()

    elif choice == '6':

        print("Thank You!")
        break

    else:
        print("Invalid Choice")