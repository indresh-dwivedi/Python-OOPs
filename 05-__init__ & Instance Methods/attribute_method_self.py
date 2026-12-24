# Attributes define an object's state.
# Methods define an object's behaviour.
# A class combines data and behaviour.
# Each instance manages its own state.
# Methods make objects more than just data containers.

# Defining Behaviour with Method...

# Instance methods are functions defined inside a class that operate on instances.
# Self refers to the current instance and is conventionally the first parameter.
# Python passes the instance automatically when calling a bound method.
# Methods access instance attributes using self.attribute.

class Course:
    def __init__(self, name):
        self.name = name
        self.enrolled_students = 0

    def report_status(self):
        print(f"{self.name} course has {self.enrolled_students} students")

python = Course("Python")
dsa = Course("DSA")

python.report_status()
dsa.report_status()

# Modifying internal state...

# Method can read and update attributes.
# Business logic can live inside methods.
# Guard clauses prevent invalid operations.
# Methods help maintain a consistent state.
# Changes to one instance do not affect another's independent attributes.
# This is a form of encapsulation.

class Course1:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.enrolled_students = 0

    def enroll(self):
        if self.enrolled_students >= self.capacity:
            return False
        self.enrolled_students += 1
        return True

    def get_enrolled_students(self):
        return self.enrolled_students

python = Course1("Python", 3)

print(python.enroll())
print(python.enroll())
print(python.enroll())
print(python.enroll())

print(python.get_enrolled_students())

# Methods calling Methods...

# A method can call another instance method.
# Use self.method_name() to call it.
# Both methods operate on the same instance.
# Return values communicate success failure.
# Smaller methods can build complex workflows.
# Promotes code reuse and the DRY principle.

class Course2:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.enrolled_students = 0

    def enroll(self):
        if self.enrolled_students >= self.capacity:
            return False
        self.enrolled_students += 1
        return True

    def register(self):
        if self.enroll():
            print("Registration Successful")
        else:
            print("Course is full")

python_oops = Course2("Python_OOPs", 3)

python_oops.register()
python_oops.register()
python_oops.register()
python_oops.register()
