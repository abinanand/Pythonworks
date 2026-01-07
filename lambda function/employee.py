employee = [
["Abin",45000,5],
["Lijo",40000,1],
["Shafi",41000,2],
["Shajeer",42000,3]
]

srt_emp_exp = sorted(employee,key=lambda lst:lst[2])
print(srt_emp_exp)

srt_emp_sal = sorted(employee,key=lambda lst:lst[1],reverse=True)
print(srt_emp_sal)