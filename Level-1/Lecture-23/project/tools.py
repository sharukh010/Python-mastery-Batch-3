from storage import books, members , next_book_id, next_member_id

def add_book(book: dict[str])->None: 
    global next_book_id
    book["id"] = next_book_id
    next_book_id += 1 
    books.append(book)

def add_member(member: dict[str])->None: 
    global next_member_id
    member["id"] = next_member_id
    next_member_id += 1 
    members.append(member)

def print_books(): 
    for book in books: 
        for data in book: 
            print(f"{data.replace("_"," ").title()}: {book[data]}")
        print("="*20)

def print_members(): 
    for member in members: 
        for data in member: 
            print(f"{data.replace("_"," ").title()}: {member[data]}")
        print("="*20)

def print_book(book: dict):
    print("="*20)
    for data in book: 
        print(f"{data.replace("_"," ").title()}: {book[data]}")
    print("="*20)

def search_books(title = None, author = None): 
    if title is not None: 
       results = [] 
       for book in books: 
           if title.lower() in book["name"].lower(): 
               results.append(book)
       return results 
    elif author is not None: 
        results = [] 
        for book in books: 
            if author.lower() in book["author"].lower():
                results.append(book)
        return results 
    return None 

def get_book_index(id: int)-> int | None:
    for i in range(len(books)):  
        if books[i]["id"] == id:
            return i 
    return None  

def get_book(index)->dict | None:
    if index < 0 or index >= len(books): 
        return None 
    return books[index]

def delete_book(id: int)-> bool: 
    index = get_book_index(id)
    if index is None: 
        return False 
    books.remove(books[index])
    return True