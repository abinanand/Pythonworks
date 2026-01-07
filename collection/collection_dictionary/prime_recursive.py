numbers=[2,4,5,10,13,14,13,11,7,9,7]
def is_prime(n):
    is_prime = True

    for i in range(2,n):

        if n%i==0:

            is_prime = False

            break

    return is_prime
recursive_prime = []
for num in numbers:

    if is_prime(num) and numbers.count(num)>1 and num not in recursive_prime:

        recursive_prime.append(num)

print(recursive_prime)