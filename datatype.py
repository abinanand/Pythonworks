"""
data type: represents the type od data variables can hold
"""
#int
#float
#string
#bool
#collectiontype (list,tuple,set,dictionary)
#none
#complex

num=18 #here data type of num will be int
employee_count="120" # data type will be string
rating= 5.0 # data type will be float
visitors_avg= 13.5555 # data type will be float
company_name="luminar technolab" # data type will be str
location='thrissur' # data type will be str
address="""
        luminar technolab
        vallamattom k7 building  
        670064

        """  # data type will be str   (Multiple lines mentioned in 3 double qoutes)

is_open=True # data type will be bool


#print()=> display message in console
#type(object)=> return data type object

student_count=30
print(type(student_count))

avg_attendance = 89.99
print(type(avg_attendance))

is_completed=False
print(type(is_completed))

student_names="""
    hari
    akhil
    arun
    ram
"""
print(type(student_names))
