library = {}

def add_book():
    isbn = input("Enter ISBN: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    year = input("Enter Year: ")

    library[isbn] = {
        "title": title,
        "author": author,
        "year": year,
        "available": True
    }
    print("Book added successfully!")

def view_books():
    for isbn, book in library.items():
        print(isbn, "->", book)

def main():
    while True:
        print("\n1. Add Book")
        print("2. View Books")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            break

main()
