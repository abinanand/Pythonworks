file_path = "Error Handling\\cart\\cart_items_100.csv"

fr = open(file_path,"r",encoding="utf-8")

import csv

reader = csv.DictReader(fr)
data = [row for row in reader]  #[{"id":,"title":,"quantity":,"user":}]

order_summary = {}

for o in data:

    title = o.get("title")
    qty = int(o.get("quantity",0))

    if title in order_summary:

        order_summary[title]+=qty

    else:
        order_summary[title]=qty
print(order_summary)

user_summary = {}

for u in data:

    user = u.get("user")
    qty = int(u.get("quantity",0))

    if user in user_summary:
        user_summary[user]+=qty
    else:
        user_summary[user]=qty
print(user_summary)

max_order = max(order_summary.values())

popular_order = [k for k,v in order_summary.items() if v==max_order]

min_order = min(order_summary.values())

cheapest_order = [k for k,v in order_summary.items() if v==min_order]

print(popular_order)
print(cheapest_order)




