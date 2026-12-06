
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}. I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(
            f"I am {self.name}, a {self.age}-year-old student. "
            f"My student ID is {self.student_id} and I am taking {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(
            f"I am {self.name}, a {self.age}-year-old teacher. "
            f"I teach {self.subject}."
        )


def main():
    student1 = Student("Kemerson Fernandez", 22, "2023-001", "BSIT")
    student2 = Student("Alina Viray", 21, "2023-002", "BSIT")
    teacher1 = Teacher("Mr. Santos", 35, "Python Programming")

    people = [student1, student2, teacher1]

    print("INHERITANCE AND POLYMORPHISM")
    print("==============================")

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Inheritance allows a child class to reuse attributes and methods from a parent class.
# Student and Teacher inherit the name and age attributes from Person.
# The super() function calls the parent class constructor.
# Polymorphism allows different classes to use the same method name with different behavior.
# Each class overrides introduce() to display its own information.
