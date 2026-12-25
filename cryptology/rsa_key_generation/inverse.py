# technically this is not required. its a wrapper function for ease of understanding
def find_inverse(e, phi_n):
    # ed = 1 mod(phi_n)
    # d = eˆ-1 mod(phi_n)
    gcd, x, y = gcdExtended(e, phi_n)
    return x % phi_n


# found online: https://www.geeksforgeeks.org/python/python-program-for-basic-and-extended-euclidean-algorithms-2/
def gcdExtended(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = gcdExtended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y
