## Overview: Classes, Objects, and Instances in Python

This project demonstrates core Object-Oriented Programming (OOP) concepts in Python using simple, real-world examples. The file instances.py contains multiple classes and instances that illustrate how data and behavior are organized and used in Python programs.

🧱 Classes

A class is a blueprint or template used to create objects. It defines:

What data an object should store (attributes / properties)

What actions an object can perform (methods)

## Example:
class Student:
    ...

* Here, Student is a class that defines what all student objects should look like and what they can do.

## Instances / Objects

An instance (or object) is a specific realization of a class.

Example:

student1 = Student("Alice", 90)
student2 = Student("Bob", 85)


student1 and student2 are instances of the Student class

Each instance has its own data, even though they share the same class

## Instance Attributes (Properties)

Instance attributes store data that is unique to each object.
They are usually defined inside the __init__ method using self.

Example:

self.name = name
self.grade = grade


Each instance gets its own copy of these values.

* * The __init__ Method (Constructor)

The __init__ method:
- Runs automatically when a new object is created
- Initializes instance attributes
- Sets up the object’s initial state

Example:

def __init__(self, name, grade):
    self.name = name
    self.grade = grade

## ⚙️ Methods (Instance Methods)

A method is a function defined inside a class that operates on an instance.

Methods always take self as the first parameter

self refers to the object calling the method

Example:

def get_info(self):
    return f"Student: {self.name}, Grade: {self.grade}"


When calling:

student1.get_info()


Python internally passes student1 as self.

## 🔄 Modifying Instance Data

Methods can modify instance attributes using self.

Example:

def update_grade(self, new_grade):
    self.grade = new_grade


This updates the data for only that specific instance.

## Class Attributes

Class attributes belong to the class itself and are shared across all instances.

Example:

class Human:
    species = "Homo sapiens"


Accessible via the class (Human.species)

Also accessible via instances (guido.species)

* * # Attribute Access and Modification

Attributes can be accessed and modified using dot notation:

guido.name = "Guido van Rossum"


Python also provides built-in functions for dynamic attribute handling:

getattr() – retrieve an attribute

setattr() – set or update an attribute

hasattr() – check if an attribute exists

delattr() – remove an attribute

These are useful when attribute names are determined at runtime.

# The __str__ Method

The __str__ method defines how an object is displayed when printed.

Example:

def __str__(self):
    return self.get_info()


Without __str__, printing an object shows a memory reference.
With __str__, it shows a human-readable description.

# Key Takeaways

Classes define structure and behavior

Instances are concrete objects created from classes

Instance attributes store object-specific data

Methods define actions an object can perform

self refers to the current object

Class attributes are shared across all instances

Python allows dynamic attribute access using built-in functions
