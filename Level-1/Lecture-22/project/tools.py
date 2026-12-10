from storage import books, members , next_book_id, next_member_id

def add_book(book: dict[str])->None: 
    book["id"] = next_book_id
    next_book_id += 1 
    books.append(book)