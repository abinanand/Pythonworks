student = {"name": "Rahul", "age": 14, "grade": "B"}

print(student["name"])

student["school"] = "Gurukulam Public School"
print(student)

student["grade"] = "A+"
print(student)

student.pop("age")
print(student)

print("name" in student)

print(len(student))

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key,value)