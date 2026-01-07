
# **kwargs = Dictionary

def display_person(**kwargs):
    #args = ("hari",23,"TVM","Kakkanad",34500)

    print(kwargs)

display_person(name="Hari",age=23,native="TVM",work_place="Kakkand",salary=34500)


def operation(*args,**kwargs):

    op =kwargs.get("key")
    if op =="max":
        return max(args)
    else:
        return min(args)

    
print(operation(10,20,30,40,key="max"))
print(operation(10,20,30,40,key="min"))


class Numbercount:

    def solution(*args,**kwargs):

        k=kwargs.get("key")
        c=0
        for i in args:
            if i==k:
                c+=1
        return c
      
 #another method 
    
class Numbercount:
    def solution(args,*kwargs):
        k=kwargs.get("key")
        return list(args).count(k)

        


num_count_instance =Numbercount()
print(num_count_instance.solution(10,20,30,10,10,20,50,key=10))