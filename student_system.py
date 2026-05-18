students = {}

# 1. Add Student
def add_student(roll_no, name, marks):
    if roll_no in students:
        return "Student already exists"
    students[roll_no] = {"name": name, "marks": marks}
    return "Student added successfully"


# 2. View Students
def view_students():
    if not students:
        return "No students found"
    
    result = []
    for roll, info in students.items():
        result.append(f"{roll} - {info['name']} - {info['marks']}")
    return result


# 3. Search Student
def search_student(roll_no):
    if roll_no in students:
        return students[roll_no]
    return "Student not found"


# 4. Update Marks
def update_marks(roll_no, new_marks):
    if roll_no in students:
        students[roll_no]['marks'] = new_marks
        return "Marks updated"
    return "Student not found"


# 5. Delete Student
def delete_student(roll_no):
    if roll_no in students:
        del students[roll_no]
        return "Student deleted"
    return "Student not found"


# Simple Menu System (loops + if-else)
def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            r = input("Roll No: ")
            n = input("Name: ")
            m = int(input("Marks: "))
            print(add_student(r, n, m))

        elif choice == "2":
            print(view_students())

        elif choice == "3":
            r = input("Roll No: ")
            print(search_student(r))

        elif choice == "4":
            r = input("Roll No: ")
            m = int(input("New Marks: "))
            print(update_marks(r, m))

        elif choice == "5":
            r = input("Roll No: ")
            print(delete_student(r))

        elif choice == "6":
            break

        else:
            print("Invalid choice")


# Run program
menu()