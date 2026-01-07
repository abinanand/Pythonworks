#starts with "pro"
words = ["program","python","profession","project","prison"]

words_with_pro = [ch for ch in words if ch.startswith("pro")]

print(words_with_pro)

#ends with "on"

words_ends_on = [ch for ch in words if ch.endswith("on")]

print(words_ends_on)