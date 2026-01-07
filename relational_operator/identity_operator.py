"""
variabes points to different operator
(is) => operator

"""

person_from_thrissur = "Arun"

person_from_ekm = "Arun"

print(person_from_thrissur == person_from_ekm) #true

print(person_from_thrissur is person_from_ekm) #true (#execptional in the case of string)

person_list_from_thrissur = ["Arun"]

person_list_from_ekm = ["Arun"]

print(person_list_from_thrissur == person_list_from_ekm) #true

print(person_list_from_thrissur is person_list_from_ekm) #false
