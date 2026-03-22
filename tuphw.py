colours = ("blue","cyan","onyx","green","charcoal","lime", "burgundy", "scarlet","amber")

bright_colors = ("blue", "cyan", "green", "lime", "scarlet", "amber")
dark_colors = ("blue","onyx", "charcoal", "burgundy", "green")

while True:
    print("1. Find only bright colors.")
    print("2. Find only dark colors.")
    print("3. Find only dark and bright colors.")
    print("4. Find all colors.")
    print("5. Count all colors.")
    print("6. Find first 3 of dark colors.")
    print("7. Find first 3 of bright colors.")
    print("8. Exit.")

    choice = input("Enter a number from 1-8.")

    if choice == "1":
        print(bright_colors.difference(dark_colors))
    elif choice == "2":
        print(dark_colors.difference(bright_colors))
    elif choice == "3":
        print(dark_colors.intersection(bright_colors))
    elif choice == "4":
        print(colours)
    elif choice == "5":
        print(len(colours))
    elif choice == "6":
        print(dark_colors[0:3])
    elif choice == "7":
        print(bright_colors[0:3])
    elif choice == "8":
        print("Thanks for using the color searcher")
        break