import utilites
import tools 


"""
storage-> our list for books, members present 
tools -> we define functions 
utilites -> anything that is related to application 
ex: app name, menu etc,
app -> main app logic
to run your app just run app.py file 
"""
print(utilites.APP_NAME)
while True: 
    print(utilites.MENU)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Adding New book: ")
            name = input("Name: ")
            author = input("Author: ")
            pages = int(input("Pages: "))
            book = {
                "id": None, 
                "name": name,
                "author": author,
                "pages": pages,
                "issued_date": None, 
                "return_by_date": None, 
                "borrow_count": 0 , 
                "borrowed_by": None, 
            }
            tools.add_book(book)
            print("Book added succesfully")
        case 2: 
            print("All Books: ")
            tools.print_books()
        case 3: 
            print("Search Book: ")
        case 4: 
            print("Update Book: ")
        case 5: 
            print("Delete Book: ")
            book_id = int(input("Book ID: "))
            deleted = tools.delete_book(book_id)
            if deleted: 
                print("Succesfully deleted the book...")
            else: 
                print("Unable to delete the book...")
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