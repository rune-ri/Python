# need to rethink this structure.
# 1. first calculate the gcd funciton.
# 2. i do prime factorization. 
# 3. first find all prime factors in range from 1 to n where n is the input.
# 4. then starting with first one, take that first one and divide till the remainder stays 0. and for each calculation append to list.
# 5. then take that list and for each common one, remove the common one and add to another list. 
# 6. use that new list to multiply and get gcd.
from is_prime import is_prime


def calculate_gcd(a, b):
    c = prime_factorization(a)
    d = prime_factorization(b)

    common = []

    for i in c[:]:
        if i in d:
            common.append(i)
            c.remove(i)
            d.remove(i)

    x = 1
    for i in common:
        x *= i

    return x


def primes_till(n):
    x = []

    for i in range(2, n + 1):
        if is_prime(i):
            x.append(i)

    return x


def prime_factorization(n):
    if n < 1:
        raise ValueError("Input must be a positive integer.")

    x = primes_till(n)
    y = []

    for i in x:
        while n % i == 0:
            n //= i
            y.append(i)

    return y
