# The initializer (__init__)...

# __init__ is a special method in python.
# It is also called a dunder method.
# It runs automatically during normal object creation.
# It initializes the object's state.
# It can assign default values to attributes.
# __new__ creates the object, __init__ initiazes it.
# __init__ must return None.

class Student:
    def __init__(self):
        self.progress = 0
        self.is_active = True

s1 = Student()
s2 = Student()
s2.progress = 20

print(s1.progress)
print(s2.progress)

# Using self and parameters...

# self refers to the current instance.
# Python passes self automatically.
# self is a naming convention, not a keyword.
# __init__ can accept additional arguments.
# Parameters are local to the object.
# Attribute belong to the object.
# self.attribute =  parameter stores a reference on the object.
# Instance attributes remain accessible after the method finishes.

class Students:
    def __init__(self, name, course):
        self.name = name
        self.course = course
        self.progress = 0

student1 = Students("Indresh", "Python")
student2 = Students("Anshika", "DSA")

print(student1.name, student1.course, student1.progress)
print(student2.name, student2.course, student2.progress)

# Instance Independencies...

# Multiple objects can be created from same class.
# Each instance maintains its own instance attributes.
# Self identifies which instance is being modified.
# Reassigning an instance attribute does not affect other instances.
# Objects share the class definition but can maintain different states.

