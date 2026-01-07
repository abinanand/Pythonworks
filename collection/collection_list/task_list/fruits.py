fruits = ["apple","banana","cherry","apple"]

updated_list = []
for f in fruits:
    if f not in updated_list:

        updated_list.append(f)

print(updated_list)