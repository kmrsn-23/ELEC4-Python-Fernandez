
import os

FILE_NAME = "students.txt"
students = []


def load_students():
    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split("|")

            if len(data) == 4:
                students.append({
                    "id": data[0],
                    "name": data[1],
                    "course": data[2],
                    "average": float(data[3])
                })


def save_students():
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


def add_student():
    print("\n--- ADD STUDENT ---")
    student_id = input("Student ID: ")

    if any(student["id"] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Full Name: ")
    course = input("Course/Section: ")

    try:
        average = float(input("General Average: "))

        if average < 0 or average > 100:
            print("Average must be between 0 and 100.")
            return

        students.append({
            "id": student_id,
            "name": name,
            "course": course,
            "average": average
        })

        save_students()
        print("Student added successfully.")

    except ValueError:
        print("Invalid average. Please enter a number.")


def display_students():
    print("\n--- STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(f"\nStudent ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']:.2f}")


def search_student():
    student_id = input("\nEnter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']:.2f}")
            return

    print("Student not found.")


def update_student():
    student_id = input("\nEnter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("\nEnter the new information.")
            name = input("Full Name: ")
            course = input("Course/Section: ")

            try:
                average = float(input("General Average: "))

                if average < 0 or average > 100:
                    print("Average must be between 0 and 100.")
                    return

                student["name"] = name
                student["course"] = course
                student["average"] = average

                save_students()
                print("Student updated successfully.")

            except ValueError:
                print("Invalid average. Please enter a number.")

            return

    print("Student not found.")


def main():
    load_students()

    while True:
        print("\n==============================")
        print(" STUDENT INFORMATION SYSTEM")
        print("==============================")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                display_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                update_student()
            elif choice == 5:
                print("Exiting program...")
                break
            else:
                print("Invalid choice. Please select 1-5.")

        except ValueError:
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()
