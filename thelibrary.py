LibraryBooks = {"The_Hobbit":"John Ronald Reuel Tolkien","Harry_Potter":"J. K. Rowling","The_Maze_Runner":"James Dashner","Guts":"Raina Telgemeier","Smile":"Raina Telgemeier","The_Hunger_Games":"Suzanne Collins"}
while True:
    print("1. Add a new book to the library.")
    print("2. Borrow a book from the library.")
    print("3. Return a book to the library.")
    print("4. View a book from the library.")
    print("5. View all your books from the library.")
    print("6. Exit.")

    
    choice = int(input("Please select a choice."))
    if choice == 1:
        bookchosen = input("Enter your choice of book.")
        authorname = input("Who is the author?")
        if bookchosen in LibraryBooks:
            print("This book already exists in the library. Please try a different book.")
            bookchosen = input("Enter a different book.")
            print("Your desired book has been added.")
        LibraryBooks[bookchosen] = authorname
        print("Your desired book has been added.")
    elif choice == 2:
        print("The books you can borrow from are listed," , LibraryBooks.keys())

    elif choice == 3:
        print("What book do you want to return?" , LibraryBooks.values())

    elif choice == 4:
        print("All books are listed" , LibraryBooks)

    elif choice == 5:
        print("The books are listed here!" , LibraryBooks.keys())

    elif choice == 6:
        print("Thank you for visiting the library!")
        break