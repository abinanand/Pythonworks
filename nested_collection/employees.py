employees = [ 

        {"ID":101,"name":"Abin","email":"abin@gmail.com","salary":40000,"department":"operations"},
        {"ID":102,"name":"Shajeer","email":"shajeer@gmail.com","salary":41000,"department":"accounts"},
        {"ID":103,"name":"Lijo","email":"lijo@gmail.com","salary":39000,"department":"design"},
        {"ID":104,"name":"Shafi","email":"shafi@gmail.com","salary":40500,"department":"developer"},
        {"ID":105,"name":"Libin","email":"libin@gmail.com","salary":40200,"department":"HR"}    
]

employee_name = [e.get("name") for e in employees]
print(employee_name)

dep_name = [e.get("department") for e in employees]
print(dep_name)

dev_employee = [e.get("name") for e in employees if e.get("department")=="developer"]
print(dev_employee)

salaries = [e.get("name") for e in employees if e.get("salary")>40000]
print(salaries)

dept_count = {}

for e in employees:

    dept=e.get("department")
    if dept in dept_count:

        dept_count[dept]+=1

    else:
        dept_count[dept]=1

print(dept_count)