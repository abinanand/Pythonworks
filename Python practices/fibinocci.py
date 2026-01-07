class Fibinocci:

    def solution(self,number):

        a = 0
        b = 1
        result =[]

        for i in range(0,number):

            result.append(a)
            a,b=b,a+b

        print(result)
    
Fibinocci_instance = Fibinocci()

Fibinocci_instance.solution(5)


