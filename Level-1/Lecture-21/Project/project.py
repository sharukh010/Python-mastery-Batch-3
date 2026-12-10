students = [
    {
        "id": 1,
        "name": "Alex",
        "age": 13,
        "marks": {
            "Math": 78,
            "Science": 85,
            "Computer Science": 55,
            "History": 89
        }
    },
    {
        "id": 2, 
        "name": "Bob",
        "age": 14,
        "marks":  {
            "Math": 78,
            "Science": 30,
            "Computer Science": 55,
            "History": 89
        }
    },
    {
        "id": 3, 
        "name": "Charlie",
        "age": 15,
        "marks":  {
            "Math": 78,
            "Science": 85,
            "Computer Science": 55,
            "History": 89
        }
    }
] # no student in the dictionary 
next_id = 4
subjects = ("Math","Science","Computer Science","History")

def add_student(student):
    students.append(student.copy()) 

def display_student(student): 
    for key in student: 
        print(f"{key.capitalize()}: {student[key]}")

def display_students(): 
    if len(students) == 0: 
        print("No student in database")
    else: 
        for student in students: 
            display_student(student)
            print("="*15)

def search_student(student_id: int | None = None,name: str | None = None): 
    if student_id is None: 
        for student in students: 
            if student["name"].lower() == name.lower(): 
                return student 
    elif name is None: 
        for student in students: 
            if student["id"] == student_id: 
                return student 
    return None 

def isFailed(marks: list)-> bool: 
    for mark in marks: 
        if mark < 35: 
            return True
    return False # student scored above 35 in all exams

def get_grade(average_marks: float) -> str: 
    if average_marks >= 90 and average_marks <= 100: 
        return "A+" 
    elif average_marks >= 80 : 
        return "A"
    elif average_marks >= 70 : 
        return "B"
    elif average_marks >= 60: 
        return "C"
    elif average_marks >= 50: 
        return "D"
    else: 
        return "F"

def get_topper(): 
    averages = []
    # is to calcualte average of all the students 
    for student in students: 
        avg = sum(student["marks"].values())/ len(subjects)
        averages.append(avg)
    max_avg = max(averages)
    index = averages.index(max_avg)
    return students[index],averages[index]

def get_subject_stats(subject_id): 
    if subject_id < 0 or subject_id > len(subjects): 
        return None 
    else: 
        subject = subjects[subject_id]
        data = {
            "high": 0 , 
            "low": 0 , 
            "avg": 0 , 
            "passed": 0 , 
            "failed": 0
        }
        marks = [student["marks"][subject] for student in students]
        highest_marks = max(marks)
        lowest_marks = min(marks)
        total_students = len(marks)
        avg_marks = sum(marks)/total_students
        failed = len([1 for student in students if student["marks"][subject] < 35])
        passed = total_students - failed
        data["high"] = highest_marks
        data["low"] = lowest_marks
        data["avg"] = avg_marks
        data["passed"] = passed
        data["failed"] = failed 
        return data 

def get_student_report(id: int)-> str: 
    student = search_student(id)
    if student is None: 
        return "Student Not found"
    total_marks = 0 
    for subject in student["marks"]: 
        total_marks += student["marks"][subject]
    average_marks = total_marks/ len(student["marks"])
    grade = get_grade(average_marks)
    marks = [student["marks"][subject] for subject in student["marks"]]
    failed = isFailed(marks)
    if failed: 
        grade = "F"

    result = f"You have {"Failed" if failed else "Passed"} the exam.."
    report = f"""============================
Report: 
Student Information: 
ID: {student["id"]}
Name: {student["name"]}
Age: {student["age"]}
===============================
Subject Marks: 
Mathematics: {student["marks"]["Math"]} 
Science: {student["marks"]["Science"]}
Computer Science: {student["marks"]["Computer Science"]}
History: {student["marks"]["History"]}
===============================
Total Marks: {total_marks}
Average Marks: {average_marks}
Grade: {grade}
Status: {result}
"""
    return report 
menu = """
====================================
       STUDENT MANAGEMENT SYSTEM
====================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student Details
5. Delete Student
6. Enter Student Marks
7. Calculate Student Grade
8. Display Class Performance
9. Display Topper
10. Display Subject Statistics
11. Generate Student Report
12. Exit"""
while True: 
    print(menu)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Student Registration: ")
            name = input("Name: ")
            age = int(input("Age: "))
            student = {
                "id": next_id,
                "name": name,
                "age": age,
                "marks": None 
            }
            next_id += 1 
            add_student(student)
            print(f"Student added succesfully...")
        case 2:
            print("Students: ") 
            display_students()
        case 3: 
            print("Search a Student:")
            print("Options:")
            print("1. Search by Student ID")
            print("2. Search by student Name")
            search_choice = int(input("Enter your choice: "))
            if search_choice == 1: 
                student_id = int(input("Student ID: "))
                student = search_student(student_id=student_id)
                if student is None: 
                    print("Student Not found")
                else: 
                    display_student(student)
            else: 
                name = input("Student Name: ")
                student = search_student(name=name)
                if student is None: 
                    print("Student Not found")
                else: 
                    display_student(student)
        case 4: 
            print("Update Student Details: ")
            student_id = int(input("Student ID: "))
            student = search_student(student_id=student_id)
            if student is None: 
                print("Student does not exists")
            else: 
                print("Options:")
                print("1. Update Name")
                print("2. Update Age")
                update_choice = int(input("Enter your choice: "))
                if update_choice == 1: 
                    name = input("Student updated Name: ")
                    student["name"] = name 
                else: 
                    age = int(input("Student updated Age: "))
                    student["age"] = age 

        case 5: 
            print("Deleting a Student: ")
            student_id = int(input("Student ID: "))
            student = search_student(student_id=student_id)
            if student is None: 
                print("Student not found")
            else: 
                students.remove(student)
                print("Student deleted Successfully")

        case 6: 
            print("Marks Assignment: ")
            student_id = int(input("Student ID: "))
            student = search_student(student_id=student_id)
            if student is None: 
                print("Student does not exists")
            else: 
                print("Enter the marks (0-100)")
                count = 0
                marks = dict.fromkeys(subjects,None) 
                while count < len(subjects):  
                    print(f"Subject: {subjects[count]}")
                    score = int(input("Score: "))
                    if score < 0 or score > 100: 
                        print("Invalid marks. Please try again...")
                        continue 
                    else: 
                        marks[subjects[count]] = score 
                        count += 1 # moving to next subject
                student["marks"] = marks.copy() 
                print("Completed marks assignment")

        case 7: 
            print("Student Grade: ")
            student_id = int(input("Student ID: "))
            student = search_student(student_id=student_id)
            if student is None: 
                print("Student not found")
            else: 
                marks = list(student["marks"].values())
                total = sum(marks)
                num_of_subjects = len(subjects)
                average_marks = total/ num_of_subjects 
                if isFailed(marks): 
                    print("Failed")
                else: 
                    print(f"Total: {total}")
                    print(f"Average marks: {average_marks}")
                    print(f"Grade: {get_grade(average_marks)}")
        case 8: 
            print("Class Performance: ")
            total_students = len(students)
            passed = len([1 for student in students if isFailed(student["marks"].values()) != True])
            failed = len([1 for student in students if isFailed(student["marks"].values())])
            """
            passed = [] 
            for student in students: 
                if isFailed(student["marks"].values()) != True: 
                     passed.append(1)          
           """
            averages = [] 
            for student in students: 
                avg = sum(student["marks"].values())/len(subjects)
                averages.append(avg)
            overall_average = sum(averages)/total_students
            lowest_average = min(averages)
            highest_average = max(averages)
            print(f"Total Registered Students: {total_students}")
            print(f"Number of passed Students: {passed}")
            print(f"Number of failed Students: {failed}")
            print(f"Overall class average: {overall_average:.2f}")
            print(f"Hightest average: {highest_average:.2f}")
            print(f"Lowest average: {lowest_average:.2f}")
        case 9: 
           if len(students) == 0: 
               print("No records found")
           else: 
               student,avg_marks = get_topper()
               print("Topper:")
               print(f"ID: {student["id"]}")
               print(f"Name: {student["name"]}")
               print(f"Average Marks: {avg_marks:.2f}")
        case 10: 
            print("Subject Statistics:")
            print("Subjects:")
            for i in range(len(subjects)): 
                print(f"{i+1}. {subjects[i]}")
            sub_choice = int(input("Enter your choice: "))
            data = get_subject_stats(sub_choice-1)
            if data is None: 
                print("Subject not found")
            else: 
                print(f"Highest marks: {data["high"]}")
                print(f"Lowest marks: {data["low"]}")
                print(f"Average marks: {data["avg"]:.2f}")
                print(f"Passed count: {data["passed"]}")
                print(f"Failed count: {data["failed"]}")

        case 11: 
            print("Student Report: ")
            student_id = int(input("Student ID: "))
            report = get_student_report(student_id)
            print(report)
        case 12: 
            print("Exiting..")
            break 