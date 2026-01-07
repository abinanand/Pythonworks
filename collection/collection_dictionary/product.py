product = {"code":"E1021","title":"JBL","category":"speaker","price":19999,"avl_qty":3}

if "category" in product:

    print(product["category"])

else:

    print("key not exist")


#update avl_qty 5 if exist, if not exist add avl_qty as 10


if "avl_qty" in product:

    product["avl_qty"]+=5

else:
    product["avl_qty"]=10

print(product)