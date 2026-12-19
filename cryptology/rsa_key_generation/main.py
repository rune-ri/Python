# rsa key genration 
# we know some things, p, q, e. 
# e should satisfy some conditinos so that is a method as well. 
# 1. n = pq. 
# 2. phi(n) = (p-1)(q - 1). but htis is only possible if p and q are coprime. this should satisfy p \neq q and p and q are prime.
# 3. then we check satisfaction of e between phi and 1. 
#   also if gcd of e and phi are 1. this requires a method to check gcd.
# 4. then we try to find d such that it is inverse of e mod phi.
# 5. then we create tuples of private and public key.

import sys
from calculate_gcd import calculate_gcd
from inverse import find_inverse


def public_key(a, b, e):
    n = a * b
    return n, e


def private_key(a, b, e):
    n = a * b
    phi_n = (a - 1) * (b - 1)

    if not check_e(e, phi_n):
        print("\nError: Invalid public exponent.")
        sys.exit(1)

    d = find_inverse(e, phi_n)
    return n, d


def check_e(e, phi_n) -> bool:
    return 1 < e < phi_n and calculate_gcd(e, phi_n) == 1


def main():
    if len(sys.argv) != 4:
        print("Usage: python main.py <p> <q> <e>")
        sys.exit(1)

    p = int(sys.argv[1])
    q = int(sys.argv[2])
    e = int(sys.argv[3])

    n, e = public_key(p, q, e)
    n1, d = private_key(p, q, e)

    print("\n" + "=" * 40)
    print("           RSA KEY GENERATION")
    print("=" * 40)

    print("\nInput values:")
    print(f"  Prime p:             {p}")
    print(f"  Prime q:             {q}")
    print(f"  Public exponent e:   {e}")

    print("\nGenerated keys:")
    print("-" * 40)
    print(f"  Public Key:          ({n}, {e})")
    print(f"  Private Key:         ({n1}, {d})")
    print("=" * 40)


if __name__ == "__main__":
    main()

