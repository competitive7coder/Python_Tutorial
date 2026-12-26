class Student:
    def __init__(self, name):
        self.name = name


class Teacher:
    def teach(self, student):
        print(f"Teaching {student.name}")


student = Student("Rahul")
teacher = Teacher()

teacher.teach(student)

# Association means two independent objects are connected or interact with each other.

# Example: A Teacher teaches a Student.
# The Teacher interacts with the Student, but neither object owns the other's lifetime.