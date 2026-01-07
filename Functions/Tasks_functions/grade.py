def grade(mark):

    for i in range(0,100):

        if mark>=90:

            return "A"  

        elif mark>=75:

            return "B"

        elif mark>=50:

            return "C"

        else:

            return "F"
print(grade(80))
