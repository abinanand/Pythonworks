"""
words = ["hello","hai","hello","is"]

Q1 W.A.P Display list of recursive words.
Q2 W.A.P Display list of non-recursive words.

"""

recursive = []
non_recursive = []

words = ["hello","hai","hello","is"]

for ch in words:

    ch_counts = words.count(ch)

    if ch_counts>1 and ch not in recursive:

        recursive.append(ch)

    elif ch_counts==1:

        non_recursive.append(ch)
print("Recursive word = ",recursive)
print("Non_recursive word = ",non_recursive)