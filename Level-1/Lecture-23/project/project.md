# **Python Project: Library Management System**

**Difficulty:** Beginner to Intermediate

**Objective:** Build a menu-driven Library Management System using Python fundamentals without using Object-Oriented Programming (OOP).

## **Problem Statement**

Create an application that allows a librarian to manage books, maintain member records, issue and return books, track borrowing history, and generate library reports.

## **1. Application Menu**

Display the following menu whenever the application runs:

```
====================================
       LIBRARY MANAGEMENT SYSTEM
====================================

1. Add New Book
2. View All Books
3. Search Book
4. Update Book Details
5. Delete Book
6. Register New Member
7. View All Members
8. Issue Book
9. Return Book
10. View Borrowed Books
11. Display Library Statistics
12. Generate Member Report
13. Display Most Borrowed Book
14. Exit

Enter your choice:
```

## **2. Functional Requirements**

**1. Add New Book**

- Register a new book in the library.
- Every book must have a unique Book ID.
- Store Book ID, title, author, category, and quantity.
- Do not allow duplicate Book IDs.
- Quantity must be greater than zero.

**2. View All Books**

- Display all registered books.
- Display Book ID, title, author, category, and available quantity.
- Show an appropriate message if no books exist.

**3. Search Book**

- Allow searching using Book ID, title, or author name.
- Support partial title and author searches.
- Display complete book details when found.
- Display an error message if no matching book exists.

**4. Update Book Details**

- Search for a book using its Book ID.
- Allow updating the title, author, category, and quantity.
- Do not allow modification of the Book ID.
- Ensure that the updated quantity is not less than the number of currently issued copies.

**5. Delete Book**

- Search using Book ID.
- Delete the corresponding book record.
- A book cannot be deleted if copies are currently issued.
- Update the collection of registered Book IDs.

**6. Register New Member**

- Register a new library member.
- Every member must have a unique Member ID.
- Store Member ID, name, age, and phone number.
- Do not allow duplicate Member IDs.
- Validate the age and phone number.

**7. View All Members**

- Display all registered library members.
- Display Member ID, name, age, and phone number.
- Show an appropriate message if no members exist.

**8. Issue Book**

- Select a member using their Member ID.
- Select a book using its Book ID.
- Check whether the member and book exist.
- Check whether at least one copy is available.
- Reduce the available book quantity by one.
- Store the issue date and expected return date.
- A member cannot borrow more than three books simultaneously.

**9. Return Book**

- Select a member using their Member ID.
- Display the books currently borrowed by that member.
- Select the book to return.
- Increase the available book quantity by one.
- Update the borrowing record with the return date.
- Calculate whether the book was returned late.

**10. View Borrowed Books**

- Display all currently issued books.
- Show Member ID, Member Name, Book ID, Book Title, Issue Date, and Expected Return Date.
- Display an appropriate message if no books are currently issued.

**11. Display Library Statistics**

Display:

- Total number of registered books.
- Total number of book copies.
- Total available copies.
- Total issued copies.
- Total registered members.
- Number of currently active borrowers.
- Most popular book category.

**12. Generate Member Report**

Generate a complete report containing:

- Member information.
- Total books borrowed.
- Currently borrowed books.
- Previously borrowed books.
- Number of late returns.
- Total outstanding late fees.

Assume a late fee of ₹5 per day after the expected return date.

**13. Display Most Borrowed Book**

- Identify the book that has been borrowed the highest number of times.
- If multiple books have the same borrowing count, display all of them.
- Display the total number of times each book was borrowed.

## **3. Technical Requirements**

Your application must use:

- Variables and data types.
- Functions with parameters and return values.
- Lists.
- Tuples.
- Sets.
- Dictionaries.
- Conditional statements.
- For and while loops.
- String manipulation methods.
- Type conversion.
- Exception handling.
- Built-in functions.
- Date and time handling using Python's `datetime` module.

## **4. Additional Challenges**

After completing the main application, implement these features:

1. Sort books alphabetically by title.
2. Display the top three most borrowed books.
3. Search members using partial names.
4. Display members who have not borrowed any books.
5. Identify duplicate book titles using sets.
6. Calculate the percentage of books currently issued.
7. Display overdue books.
8. Prevent members from borrowing the same book multiple times simultaneously.
9. Validate all user inputs.
10. Maintain a complete borrowing history even after books are returned.
11. Allow searching books by category.
12. Display the member who has borrowed the highest number of books.

## **5. Sample Data Structure**

You can use the following structure to organize your application data.

**Books dictionary:**

```
books = {    101: {        "title": "Harry Potter",        "author": "J.K. Rowling",        "category": "Fantasy",        "quantity": 5,        "available": 3    },    102: {        "title": "Atomic Habits",        "author": "James Clear",        "category": "Self Help",        "quantity": 4,        "available": 4    }}
```

**Members dictionary:**

```
members = {    1: {        "name": "Rahul",        "age": 20,        "phone": "9876543210"    }}
```

**Borrowing records:**

```
borrow_records = [    (1, 101, "2026-12-01", "2026-12-14", None),    (1, 102, "2026-12-02", "2026-12-15", "2026-12-10")]
```

Each borrowing record contains:

`(Member ID, Book ID, Issue Date, Due Date, Return Date)`

A `None` return date indicates that the book has not yet been returned.

## **6. Development Guidelines**

Build the application in the following order:

1. Create the data structures.
2. Implement book management functions.
3. Implement member management functions.
4. Implement book issuing and returning.
5. Implement library statistics.
6. Implement reports.
7. Add input validation and exception handling.
8. Implement the additional challenges.

**Your goal:** Build a complete Library Management System using functions and Python's built-in data structures. Do not use classes, objects, or external databases.