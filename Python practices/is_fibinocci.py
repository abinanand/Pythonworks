class Is_Fibinocci:

    def solution (self,number):

        is_fibo_number = False

        p=0
        c=1
        n=p+c

        while (n<=number):
            n=p+c
            p=c
            c=n
            if n==number:
                is_fibo_number = True
                break

        return is_fibo_number
    
class_instance = Is_Fibinocci()
print(class_instance.solution(15))
print(class_instance.solution(8))
