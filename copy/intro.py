"""
copy.py

    *shallow copy (creates outer object copy)  => from copy import copy 
    *deepcopy (creates both outer and inner object copy)   => from copy import deepcopy 

"""

###################Deepcopy###################

from copy import deepcopy

arun_fvt_food = [
        ["dosa","tea"],
        ["meals","lime juice"],
        ["chappathy","lime tea"]
]

resin_fvt_food = deepcopy(arun_fvt_food)

resin_fvt_food[0][0]="idly"

print("Resin fvt = ",resin_fvt_food)
print("Arun fvt = ",arun_fvt_food)

#################Shallowcopy###################

from copy import copy

vrinda_fvt_color = ["blue","black"]

shiva_fvt_color = copy(vrinda_fvt_color)

shiva_fvt_color.append("red")

print("vrinda fvt = ",vrinda_fvt_color)
print("shiva fvt = ",shiva_fvt_color)

