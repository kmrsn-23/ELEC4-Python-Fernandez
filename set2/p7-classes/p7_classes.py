
class Subject:
    def __init__(self, subject_name):
        self.subject_name = subject_name


class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade

    def display_info(self):
        print(f"\nStudent ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course/Section: {self.course}")
        print(f"General Average: {self.__grade:.2f}")

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully.")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")


class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"\n===== SECTION: {self.section_name} =====")

        for student in self.students:
            student.display_info()


def main():
    subject = Subject("Programming")

    section = Section("BSIT-IV-C")

    student1 = Student("2023-001", "Kemerson Fernandez", "BSIT-IV-C", 90)
    student2 = Student("2023-002", "Alina Viray", "BSIT-IV-C", 99)
    student3 = Student("2023-003", "Vladilyn Ranola", "BSIT-IV-C", 95)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("STUDENT MANAGEMENT SYSTEM")
    print("Subject:", subject.subject_name)

    print("\n--- UPDATING STUDENT GRADE ---")
    student2.update_grade(96)

    print("\n--- DISPLAYING ALL STUDENTS ---")
    section.display_students()


if __name__ == "__main__":
    main()
