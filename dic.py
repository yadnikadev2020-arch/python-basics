student = {
    "name": "Alice",
    "age": 16,
    "grade": "10th"
}

def display_student(info):
    for key, value in info.items():
        print(key.capitalize(), ":", value)

student["city"] = "New York"
display_student(student)
