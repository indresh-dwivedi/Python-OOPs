# Why do we need Classes...

# Built-in types represent common kinds of data.
# Real-world entities require more complex structures.
# An entity can have both data and behaviour.
# Classes allow us to create custom data types.
# OOP combines related data and behaviour into objects.

# The class keyword...

# A class defines a custom type.
# It acts as a blueprint for creating instances.
# Python uses the class keyword to define classes.
# Class names follow the PascalCase convention.
# pass acts as a placeholder for an empty body.
# Executing a class definition creates a class object.

# Instantiation...

# Instantiation means creating an instance of a class.
# A class is like a function to create an instance.
# Multiple instances can be created from one class.
# Each instance normally has a separate identity.
# The is operator compares object identity.

class Course:
    pass

print(Course)
python_course = Course()
dsa_course = Course()

print(python_course is dsa_course) # False

# State and Attributes...

# Attributes store information about an object.
# State is the current collection of attribute values.
# Attributes can be accessed using dot notation.
# Custom instances can usually acquire dynamically.
# Each instance maintains its own instance attributes.
# Reassigning one instance's attribute does not change another's.

class Course1:
    pass

python_course = Course1()
dsa_course = Course1()

python_course.students = 100
python_course.title = "Python Bootcamp"

dsa_course.students = 200
dsa_course.title = "DSA Bootcamp"

python_course.students = 1000

print(dsa_course.__dict__)
print(python_course.__dict__)

# Defining Behaviour (Methods)...

# Methods define what an object can do.
# Instance methods are defined inside a class.
# self refers to the current instance.
# Python automatically passes the instance during a method call.
# Methods can read and modify instance attributes.
# The same method implementation is shared across instances.
# self is a naming convention, not a keyword.

class Course2:
    def display_details(self):
        print(f"{self.title} has {self.students} enrolled in it")

    def enroll_students(self):
        self.students = self.students + 1

python_course = Course2()
python_course.title = "Python OOPs"
python_course.students = 100
python_course.display_details()

# Classes are objects too...

# Everything in python is an object, including classes.
# A class definition creates a class object By default, classes are instance of "type".
# Classes can be assigned to variables and passed to functions.
# type() returns the instance of an object.
# isinstance() checks whether an object belongs to a class or its subclasses.

class Course3:
    pass

python_course = Course3()
print(type(python_course))
print(type(Course3))
print(isinstance(python_course, Course3))
print(type(str))

# Limitations of Manual Attribute Assignment.

# Attributes must be assigned separated to every instance.
# This leads to repititive code.
# Missing attributes can cause AttributeError.
# Objects may end up in an incomplete state.
# __init__() solves this through automatic initialisation.
