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
            print("1.Book ID\n2.Title\n3.Author")
            sub_choice = int(input("Choose one option: "))
            match sub_choice:
                case 1: 
                    book_id = int(input("Book ID: "))
                    index = tools.get_book_index(book_id)
                    if index is None: 
                        print("Book not found...")
                    else: 
                        book = tools.get_book(index)
                        tools.print_book(book)
                case 2: 
                    title = input("Title: ")
                    books = tools.search_books(title)
                    for book in books: 
                        tools.print_book(book)
                case 3: 
                    author = input("Author: ")
                    books = tools.search_books(author=author)
                    for book in books: 
                        tools.print_book(book)
        case 4: 
            print("Update Book: ")
            book_id = int(input("Book ID: "))
            index = tools.get_book_index(book_id)
            if index is None: 
                print("Book not found..")
            else: 
                book = tools.get_book(index)
                print("1.Name\n2.Author\n3.Pages")
                sub_choice = int(input("Choose one to update: "))
                match sub_choice: 
                    case 1: 
                        name = input("Name: ")
                        book["name"] = name 
                        print("Name updated...")
                    case 2: 
                        author = input("Author: ")
                        book["author"] = author 
                        print("Author updated...")
                    case 3: 
                        pages = int(input("Pages: "))
                        if pages <=0:
                            print("Invalid pages count..")
                        else: 
                            book["pages"] = pages 
                            print("Pages count update...")
                    case _ : 
                        print("Invalid choice..")

        case 5: 
            print("Delete Book: ")
            book_id = int(input("Book ID: "))
            deleted = tools.delete_book(book_id)
            if deleted: 
                print("Succesfully deleted the book...")
            else: 
                print("Unable to delete the book...")
        case 6: 
            # members = []
            print("Member Registration: ")
            name = input("Name: ")
            age = int(input("Age: "))
            date = input("Date (DD-MM-YYYY): ")
            member = {
                "id":None,
                "name":name,
                "age":age,
                "member_since":date,
                "borrow_count":0,
            }
            # members.append(member)
            tools.add_member(member)
            print("Member added succesfully...")
        case 7: 
            print("All Members: ")
            tools.print_members()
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