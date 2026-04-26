import random

# Check if number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Find primitive root (basic version)
def is_primitive_root(g, p):
    required = set(range(1, p))
    actual = set(pow(g, i, p) for i in range(1, p))
    return required == actual

# Generate random private key
def generate_private_key(p):
    return random.randint(2, p - 2)

# Diffie-Hellman function
def diffie_hellman(p, g):
    # Generate private keys
    a = generate_private_key(p)  # Alice
    b = generate_private_key(p)  # Bob

    # Public keys
    A = pow(g, a, p)
    B = pow(g, b, p)

    # Shared secrets
    key_A = pow(B, a, p)
    key_B = pow(A, b, p)

    return a, b, A, B, key_A, key_B


print("=== Secure Diffie-Hellman ===")

# Input prime p
p = int(input("Enter a prime number (p): "))
if not is_prime(p):
    print("❌ Error: p must be prime")
    exit()

# Input base g
g = int(input("Enter base (g): "))
if not is_primitive_root(g, p):
    print("⚠️ Warning: g may not be a primitive root (still works but not ideal)")

# Run DH
a, b, A, B, key_A, key_B = diffie_hellman(p, g)

print("\n--- Keys ---")
print("Alice Private Key:", a)
print("Bob Private Key:", b)

print("\n--- Public Keys ---")
print("Alice Public Key:", A)
print("Bob Public Key:", B)

print("\n--- Shared Secret ---")
print("Alice Computes:", key_A)
print("Bob Computes:", key_B)

# Verify
if key_A == key_B:
    print("✅ Key Exchange Successful")
else:
    print("❌ Error in Key Exchange")