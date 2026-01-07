#Input: {"Aju": 92, "Binu": 76, "Chandru": 64}
#output: {'Aju': 'A', 'Binu': 'B', 'Chandru': 'C'}

marks = {"Aju": 92, "Binu": 76, "Chandru": 64}

grades = {name:"A" if mark>=90 else "B" if mark>=70 else "c" for name,mark in marks.items()}

print(grades)


