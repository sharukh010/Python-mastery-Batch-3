import utilites

print(utilites.APP_NAME)
while True: 
    print(utilites.MENU)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Adding New book: ")
        case 2: 
            print("All Books: ")
        case 3: 
            print("Search Book: ")
        case 4: 
            print("Update Book: ")
        case 5: 
            print("Delete Book: ")
        case 6: 
            print("Member Registration: ")
        case 7: 
            print("All Members: ")
        case 8: 
            print("Issue Book: ")
        case 9: 
            print("Return Book: ")
        case 10: 
            print("View Borrowed Books: ")
        case 11: 
            print("Library Stats: ")
        case 12: 
            print("Member Report: ")
        case 13:
            print("Most Borrowed Book: ")
        case 14: 
            print("Exiting...")
            break 
        case _:  
            print("Invalid choice...")