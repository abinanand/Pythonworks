lst =[10,20,11,12,14]

even_lst = list(map(lambda n:n%2==0,lst))

is_all_even = all(even_lst)

print(is_all_even)


lst=["housefull","beutiful","peaceful","harmful","thinkful","powerful"]

ends_ful = list(map(lambda w:w.endswith("ful"),lst))

is_ends_full = all(ends_ful)

print(is_ends_full)

# is there any word starting with "pro" in words

words = ["program","problem","perfect","apple"]

words_with_pro = list(map(lambda w:w.startswith("pro"),words))

is_starts_pro = any(words_with_pro)

print(is_starts_pro)

#prime number

number = 15

is_prime = (not any ([number%i==0 for i in range(2,number)]))

print(is_prime)

