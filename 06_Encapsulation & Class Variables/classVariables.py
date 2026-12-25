# Class Variables...

# Instance variables store object-specific data.
# Some data needs to be shared across objects.
# Duplicating shared data makes updates difficult.
# Class variables solve this problem.
# They belong to the class rather than individual instances.

# Defining Class Variables...

# Defined inside a class, outside its methods.
# Stored on the class object.
# Accessible without creating an instance.
# Instance can also access class variables.
# Instance variables are generally defined using self.

class Student:
    platform = "NextGen CTO"

    def __init__(self, name):
        self.name = name
        self.progress = 0

print(Student.platform)

s1 = Student("Indresh")
s2 = Student("Anshika")

print(s1.platform)
print(s2.platform)

# Practical Use Case: Instance Counter

# Class Variables can track aggregate information.
# Initialize a shared counter to zero.
# Increment it inside __init__.
# Update the counter using the class name.
# Every instance creation updates the same counter.

class Student1:
    total_students = 0

    def __init__(self, name):
        self.name = name
        self.progress = 0
        Student1.total_students += 1

s1 = Student1("Indresh")
s2 = Student1("Isha")
s3 = Student1("Anshika")

print(Student1.total_students)

# Attribute lookup chain...

# Class Variables can be accessed through instances.
# For ordinary attributes, python checks the instance first.
# If not found, it searches the class and its base classes.
# If still not found, it raises AttributeError.


# The shadowing trap...

# Reading a class variable through an instance is allowed.
# Assigning to an ordinary attribute through an instance creates or updates an instance attribute.
# The original class variable remains unchanged.
# The instance variable hids the class variable.
# This is called attribute shadowing.

class Student2:
    course_fee = 500

    def __init__(self, name):
        self.name = name
        self.progress = 0

s1 = Student2("Madhav")
s2 = Student2("Raghav")

print(s1.course_fee)
print(s2.course_fee)

s1.course_fee = 5000

print(s1.course_fee)
print(s2.course_fee)

del s1.course_fee

print(s1.course_fee)
print(s2.course_fee)

# Mutable Class Variables...

# Mutable class variables are shared across instances.
# Modifying them affects all instances using them.
# This can cause unintended data sharing.

# Use Instance variables when each object needs independent mutable data.

class Student3:
    courses = []

    def __init__(self):
        self.progress = 0

s1 = Student3()
s2 = Student3()

print(s1.courses)
print(s2.courses)

s1.courses.append("Python")

print(s1.courses)
print(s2.courses)
