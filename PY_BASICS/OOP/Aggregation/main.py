
class Teacher:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, teacher):
        self.teacher = teacher


teacher = Teacher("Amit")
department = Department(teacher)

print(department.teacher.name)

# Aggregation is a weaker HAS-A relationship.
# One object contains or refers to another object, but the contained object can exist independently.
# Example: A Department has Teachers.
# Aggregation is a weaker HAS-A relationship.

# Even if the Department object is deleted, the Teacher object can still exist.