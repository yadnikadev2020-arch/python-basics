class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def introduce(self):
        print("Hi, I am", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)

s1 = Student("Alice", 16, "10th")
s2 = Student("Bob", 15, "9th")

s1.introduce()
print()
s2.introduce()
