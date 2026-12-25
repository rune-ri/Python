import math
import random


def is_prime(number):
    """Check whether a number is prime"""
    if number < 2:
        return False

    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True


def generate_prime():
    """Geenrates random 32 bit primes"""
    while True:
        candidate = random.getrandbits(32)
        # so the parameter of 32 decides the bit size

        candidate |= (1 << 31) | 1
        # bitwise calculations.
        # so we take binary rep of 1 and shift it to 31st
        #   place and then combine it as in add it i think
        #   with bit rep of 1
        #   this forces first and last bit to 1
        # this is like candidate = candidate | (.....)

        if is_prime(candidate):
            return candidate


# --- The above code did the creation of valid prime


def generate_key():
    """Generates a small rsa public and private key"""
    p = generate_prime()
    q = generate_prime()

    # we do not want both primes to be same, probabilty is small, but still
    while q == p:
        q = generate_prime()

    n = p * q
    # the parameters of rsa
    phi = (p - 1) * (q - 1)
    # totient

    e = 65537
    # public expo

    # private expo
    d = pow(e, -1, phi)

    return (p, q, n, phi, e, d)


# --- The above code is for generating the public and private keys


def main():
    p, q, n, phi, e, d = generate_key()

    print("========== RSA KEY GENERATION ==========")

    print(f"Prime p:       {p}")
    print(f"Prime q:       {q}")

    print(f"\nModulus n:     {n}")
    print(f"Totient phi:   {phi}")

    print(f"\nPublic exponent e:  {e}")
    print(f"Private exponent d: {d}")

    print("\n========== PUBLIC KEY ==========")
    print(f"(n, e) = ({n}, {e})")

    print("\n========== PRIVATE KEY ==========")
    print(f"(n, d) = ({n}, {d})")

    # Verify that the generated keys work.
    test_message = 12345

    signature = pow(test_message, d, n)
    recovered_message = pow(signature, e, n)

    print("\n========== RSA TEST ==========")
    print(f"Original message:   {test_message}")
    print(f"Signature:          {signature}")
    print(f"Recovered message:  {recovered_message}")

    assert recovered_message == test_message
    print("RSA verification successful!")


if __name__ == "__main__":
    main()

# --- The above main method is done by ai coz it was easy and just exhaustive.
