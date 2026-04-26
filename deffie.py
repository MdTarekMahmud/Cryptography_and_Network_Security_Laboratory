def diffie_hellman(p, g, a, b):
    # Alice computes
    A = pow(g, a, p)

    # Bob computes
    B = pow(g, b, p)

    # Shared secrets
    key_A = pow(B, a, p)
    key_B = pow(A, b, p)

    return A, B, key_A, key_B

print("=== Diffie-Hellman Key Exchange ===")
# Public values
p = int(input("Enter a prime number (p): "))
g = int(input("Enter base (g): "))

# Private keys
a = int(input("Enter Alice's private key: "))
b = int(input("Enter Bob's private key: "))

# Run algorithm
A, B, key_A, key_B = diffie_hellman(p, g, a, b)

print("\n--- Results ---")
print("Alice's Public Key:", A)
print("Bob's Public Key:", B)

print("Shared Key (Alice):", key_A)
print("Shared Key (Bob):", key_B)
# Check correctness
if key_A == key_B:
    print("Key Exchange Successful ✅")
else:
    print("Error in Key Exchange ❌")