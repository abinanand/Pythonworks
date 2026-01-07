python_students = {"Alice", "Bob", "Charlie"}
ml_students = {"Bob", "David", "Eve"}

both = python_students.intersection(ml_students)
print("Both:", both)

only_python = python_students.difference(ml_students)
print("Only Python:", only_python)

either_or_both = python_students.union(ml_students)
print("Either or Both:", either_or_both)