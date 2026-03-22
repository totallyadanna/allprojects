dictionary = {"apple":"an sweet red, yellow or green fruit", "house":"a building where people live", "school":"a place where students learn and tecahers teach", "water":"a liquid essential for life", "bag":"a container ued to carry items","road":"a paved path for vehicles to drive on"}
while True:
    print("1. View dictionary.")
    print("2. Search for a word.")
    print("3. Add a word.")
    print("4. Delete a word.")
    print("5. Check how many words.")
    print("6. Exit.")

    choice = int(input("Enter a number from 1-6."))

    if choice == 1:
        print("Here are our words in the dictionary.")
        print(dictionary)

    elif choice == 2:
        search = input("Enter the word you are searching for.")
        if search not in dictionary:
            input("Error, enter a word that is in dictionary.")
        else:
            print(dictionary [search])
        
    elif choice == 3:
        addingvalue = input("Enter the word you want to add:")
        if addingvalue in dictionary:
            input("Error, word already exists in dictionary.")

        else:
            addingdef = input("Enter the definition.")
            dictionary [addingvalue] = [addingdef]
            print("Word has been added.")
            print(dictionary)

    elif choice == 4:
        delword = input("Enter the word you want to delete:")
        if delword not in dictionary:
            input("This word is not in the dictionary. Re-enter.")
        else:
            del dictionary [delword]
            print(dictionary)

    elif choice == 5:
        print(len(dictionary))

    elif choice == 6:
        print("Thanks for using the dictionary! :)")
        break