class Student:
    def __init__(self, name, grade):
        self.name = name    # Instance property
        self.grade = grade  # Instance property

    def update_grade(self, new_grade):
        """Updates the student's grade."""
        self.grade = new_grade  # Modifying an instance property

    def get_info(self):
        """Returns formatted student details."""
        return f"Student: {self.name}, Grade: {self.grade}"

# Creating instances
student1 = Student("Alice", 90)
student2 = Student("Bob", 85)

# Accessing instance properties
print(student1.get_info())  # Output: Student: Alice, Grade: 90

# Using an instance method to modify properties
student2.update_grade(88)
print(student2.get_info())  # Output: Student: Bob, Grade: 88


class Human:
    species = "Homo sapiens"
    def __init__(self, name):
        self.name = name

guido = Human("Guido")
print(guido.species)
# => Homo sapiens
print(guido.name)
# => Guido

# Changing species and name using dot notation
guido.species = "Python programmer"
guido.name = "Guido van Rossum"

print(guido.species)
# => Python programmer
print(guido.name)
# => Guido van Rossum

# Adding new attributes using dot notation
guido.nationality = "Dutch"
print(guido.nationality)
# => Dutch

##etattr() retrieves the value of an attribute.
#setattr() changes the value of an attribute, just as you would with dot notation.
#hasattr() checks for the presence of an attribute.
#delattr() removes an attribute from a class or object.

#NOTE: getattr() also allows us to provide an optional third argument as a default value if the attribute does not exist.
my_attr = "is_a_friend"
getattr(guido, my_attr, False)
# => False

# Oh no! Let's try again.
setattr(guido, my_attr, True)
getattr(guido, my_attr, False)
# => True

class Employee:
    def __init__(self, name, position, salary):
        self.name = name        # Instance property
        self.position = position  # Instance property
        self.salary = salary      # Instance property

    def give_raise(self, amount):
        """Increases the employee's salary by a given amount."""
        self.salary += amount

    def get_info(self):
        """Returns formatted employee details."""
        return f"Employee: {self.name}, Position: {self.position}, Salary: ${self.salary}"
    def __str__(self):
        return self.get_info()

    
# Creating an instance of Employee
employee1 = Employee("John Doe", "Software Engineer", 80000)
print(employee1)

print(employee1.get_info())  # Output: Employee: John Doe, Position: Software Engineer, Salary: $80000

class Table:
    def __init__(self, material, shape, color=None):
        self.material = material  # Instance property
        self.shape = shape        # Instance property
        self.color = color        # Optional instance property

    def get_info(self):
        """Returns formatted table details."""
        return f"Table: Material={self.material}, Shape={self.shape}, Color={self.color}"
    """Here, get_info() is an instance method that accesses the instance properties material, shape, and color 
    to return a formatted string with the table's details.
    So it: Looks inside the object, Reads its attributes, and returns a formatted string with the table's details. 
    The color property is optional and can be None if not provided during instantiation."""
    
Table1 = Table("wood", "rectangle", "brown")
print(Table1.get_info())  # Output: Table: Material=wood, Shape=rectangle


# Table1 = Table("wood", "rectangle", "brown")
# print(f"Table1: Material={Table1.material}, Shape={Table1.shape}, Color={Table1.color}")
# Table2 = Table("metal", "round")
# Table2.color = "silver"  # Adding color property after instantiation
# print(Table2.color)
# print(Table1.color)
# Table1.material = "plastic"  # Modifying material property of Table1
# print(Table1.material)

# print(f"Table1: Material={Table1.material}, shape={Table1.shape}, color={Table1.color}")