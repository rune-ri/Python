# this is the code for a server.
# it will perform a couple of fucntions.
# 1. it will generate the rsa key pairs.
# 2. Listen for connections.
# 3. Send the public key to the client when asked.
# 4. receive a message and proof and then verify 
#   them and then produce a result based on the verification.

import socket
import json 
# need this because the data sent is in format of json. 
#   so we use loads and dumps as methods.
import random 
import math 

# now the keypair generation script can be sent here.
# i dont wanna edit and make it overcomplicated. ill put everyting here copy-paste.

def is_prime(number):
    """Check whether a number is prime."""
    if number < 2:
        return False

    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True

def generate_prime():
    """Generate a random 32-bit prime."""
    while True:
        candidate = random.getrandbits(32)
        candidate |= (1 << 31) | 1

        if is_prime(candidate):
            return candidate

def generate_keypair():
    """Generate RSA public and private keys."""

    e = 65537

    while True:
        p = generate_prime()
        q = generate_prime()

        if p == q:
            continue

        n = p * q
        phi = (p - 1) * (q - 1)

        if math.gcd(e, phi) == 1:
            break

    d = pow(e, -1, phi)

    return n, e, d

# similar code but done by ai this time. some differences but nothing major.


def send_json(connection,data):
    """Sends a json object with a new line."""
    message = json.dumps(data)+"\n"
    connection.sendall(message.encode())
    # we need encode coz the message sent is always encoded for http connections

def receive_json(connection):
    """Receives a json object"""
    message = connection.makefile("r").readline()
    if not message:
        return None
    return json.loads(message)

# RSA verification.

def verify_request(data, proof, e, n):
    
    print("\n========== INCOMING ATTEMPT ==========")

    print(f"Received data:  {data}")
    print(f"Received proof: {proof}")

    # now we do the actual verificaiton
    calculated_data = pow(proof, e, n)
    print("\n========== RSA VERIFICATION ==========")

    print(f"Calculated data: {calculated_data}")
    print(f"Expected data:   {data}")
    # all print statements are copy paste. it is exhuasting to do that. the rest is mine.
    #
    if calculated_data = data:
        print("\nMath check: SUCCESS")
        # we need the data bytes so:
        data_bytes = data.to_bytes(8, byteorder="big")
        # byte order big does most significant byte first.
        # so big endian

        print(f"Message bytes: {data_bytes}")
        print(f"First byte:    {data_bytes[0]:#04x}")

        if data_bytes[0] == 0x01:
            print("\nDECISION: UNLOCKED")

            return {
                "status": "UNLOCKED",
                "reason": "Valid proof and unlock opcode 0x01 detected"
            }
        else:
            print("\nDECISION: VALID PROOF, BUT IGNORED")

            return {
                "status": "VALID_PROOF_IGNORED",
                "reason": "Math matched, but first byte was not 0x01"
            }
    else:
        print("\nMath check: FAILED")
        print("DECISION: REJECTED")

        return {
            "status": "REJECTED",
            "reason": "Verification math failed"
        }

# now the main server section 
#
def main():
    print("generating rsa pair..")
    n,e,d = generate_keypair()


    print("\n========== SERVER RSA KEYS ==========")
    print(f"Public modulus n: {n}")
    print(f"Public exponent e: {e}")
    print(f"Private exponent d: {d}")

    print("\nPrivate key remains on the server.")
    print("Only the public key will be shared.")

    # now we start the server to run
    server = socket.socket(AF_INET, SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    # on generally the whole socket layer.
    # reuse the socket. this tells the os to allow such.
    # got it from internet.
    # number 1 enables and 0 disables.

    server.bind(("127.0.0.1", 9999))
    server.listen()
    # start listening, doesnt accept yet.

    print("\n========== SERVER STARTED ==========")
    print("Listening on 127.0.0.1:9999")
    print("Waiting for attackers...\n")

    while True:
        connection, address = server.accept()
        with connection:
            print(f"\nClient connected: {address}")
            send_json(connection, {
                "n": n,
                "e": e
            })

            print("Public key sent to the client.")
            request = receive_json(connection)

            if request is None:
                print("Client disconnectioned without sending the request.")

                continue
            data = request["data"]
            proof = request["proof"]

            response = verify_request(data, proof, e, n)
            #this is to verify te reponse.

            send_json(connection, response)
            print("\nResponse sent to client.")
            print("Waiting for next connection...")

if __name__ == "__main__":
    main()
