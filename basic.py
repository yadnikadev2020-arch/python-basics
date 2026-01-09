# ------------------------------
# Python Basics Demo
# ------------------------------

# 1. Operators
a = 10
b = 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# 2. Lists
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
fruits.remove("banana")
print("Fruits:", fruits)
print("First fruit:", fruits[0])

# 3. Tuples
colors = ("red", "green", "blue")
print("Tuple element:", colors[1])

# 4. Dictionaries
person = {"name": "Alice", "age": 16}
person["city"] = "NY"
print("Dictionary:", person)
print("Person's name:", person["name"])

# 5. Sets
unique_fruits = {"apple", "banana", "cherry"}
unique_fruits.add("orange")
unique_fruits.remove("banana")
print("Set:", unique_fruits)

# 6. Loops
print("For loop:")
for i in range(5):
    print(i)

print("While loop:")
count = 0
while count < 3:
    print(count)
    count += 1

# Looping through a list
print("Looping through fruits:")
for fruit in fruits:
    print(fruit)

# 7. Functions
def greet(name):
    print("Hello", name)

greet("Alice")

def add(a, b):
    return a + b

print("Sum:", add(5, 3))

# 8. Classes and Objects
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is", self.name)

p1 = Person("Alice", 16)
p1.greet()
print("Age:", p1.age)

# 9. Modules
import math
print("Square root of 16:", math.sqrt(16))
print("Value of pi:", math.pi)
