# RSA Cryptosystem Implementation with Steps in Output

import random
from math import gcd

# --- Step 1: Function to find modular inverse ---
def mod_inverse(e, phi):
    """Extended Euclidean Algorithm to find modular inverse"""
    def egcd(a, b):
        if a == 0:
            return b, 0, 1
        g, y, x = egcd(b % a, a)
        return g, x - (b // a) * y, y
    g, x, y = egcd(e, phi)
    if g != 1:
        raise Exception('Modular inverse does not exist')
    return x % phi

# --- Step 2: Function to check prime ---
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

# --- Step 3: Generate random prime numbers ---
def generate_prime(start=100, end=300):
    while True:
        p = random.randint(start, end)
        if is_prime(p):
            return p

# --- Step 4: RSA Key Generation ---
def generate_keys():
    print("Step 1: Generating two prime numbers p and q...")
    p = generate_prime()
    q = generate_prime()
    while q == p:
        q = generate_prime()
    print(f"  Selected primes: p = {p}, q = {q}")

    n = p * q
    phi = (p - 1) * (q - 1)
    print(f"Step 2: Compute n = p * q = {n}")
    print(f"Step 3: Compute φ(n) = (p-1)*(q-1) = {phi}")

    # Choose e such that gcd(e, phi) = 1
    e = 65537  # Commonly used value
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2
    print(f"Step 4: Choose public exponent e = {e}")

    # Calculate d
    d = mod_inverse(e, phi)
    print(f"Step 5: Compute private exponent d = {d}")

    print(f"Public Key = (e={e}, n={n})")
    print(f"Private Key = (d={d}, n={n})\n")

    return (e, n), (d, n)

# --- Step 5: Encryption ---
def encrypt(message, public_key):
    print("Step 6: Encryption Process...")
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in message]
    print(f"  Converting message to numbers: {[ord(c) for c in message]}")
    print(f"  Ciphertext (after encryption) = {cipher}\n")
    return cipher

# --- Step 6: Decryption ---
def decrypt(ciphertext, private_key):
    print("Step 7: Decryption Process...")
    d, n = private_key
    plain = [chr(pow(char, d, n)) for char in ciphertext]
    print(f"  Decrypted numbers: {[pow(c, d, n) for c in ciphertext]}")
    message = ''.join(plain)
    print(f"  Original Message after decryption = {message}\n")
    return message

# --- Demonstration ---
if __name__ == "__main__":
    public_key, private_key = generate_keys()

    message = input("Enter the message to encrypt: ")
    print("Original Message:", message, "\n")

    cipher = encrypt(message, public_key)
    decrypted = decrypt(cipher, private_key)

    print("Final Result:")
    print(" Original Message  :", message)
    print(" Encrypted Message :", cipher)
    print(" Decrypted Message :", decrypted)
