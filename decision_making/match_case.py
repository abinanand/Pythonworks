
option =int(input("press 1 for tea, press 2 for coffee, press 3 for without"))

match option:

    case 1:
        print("Selected tea")

    case 2:
        print("Selected coffee")

    case 3:

        print("selected without")

    case  _:
        print("invalid")