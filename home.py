students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Course": course
    }

    students.append(student)
    print("Student Added Successfully!\n")


def view_students():
    if not students:
        print("No student records found.\n")
        return

    print("\n----- Student Records -----")
    for s in students:
        print(f"Roll No : {s['Roll']}")
        print(f"Name    : {s['Name']}")
        print(f"Age     : {s['Age']}")
        print(f"Course  : {s['Course']}")
        print("-" * 25)


def search_student():
    roll = input("Enter Roll No to Search: ")

    for s in students:
        if s["Roll"] == roll:
            print("\nStudent Found")
            print(s)
            return

    print("Student Not Found.\n")


def update_student():
    roll = input("Enter Roll No to Update: ")

    for s in students:
        if s["Roll"] == roll:
            s["Name"] = input("Enter New Name: ")
            s["Age"] = input("Enter New Age: ")
            s["Course"] = input("Enter New Course: ")
            print("Student Updated Successfully!\n")
            return

    print("Student Not Found.\n")


def delete_student():
    roll = input("Enter Roll No to Delete: ")

    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("Student Deleted Successfully!\n")
            return

    print("Student Not Found.\n")


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")