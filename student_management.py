import json

students = []

def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []

def add_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(3):
        mark = int(input(f"Enter subject {i+1} marks: "))
        marks.append(mark)

    average = sum(marks) / len(marks)

    student = {
        "name": name,
        "marks": marks,
        "average": average
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print(student)

def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student found:", student)
            return

    print("Student not found.")

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("Records saved successfully!")

def main():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Save Records")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            save_students()

        elif choice == "5":
            save_students()
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    load_students()
    main()