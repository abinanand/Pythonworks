"""
RECURSION

    * A funstion call itself is called recursion

"""

def display_hello_world(limit):

    if limit == 0:

        return
    
    print("Hello World")

    return display_hello_world(limit-1)

display_hello_world(5)


def display_number(limit):

    if limit==0:
        return 1
    
    print(limit)

    return display_number(limit-1)

display_number(15)
