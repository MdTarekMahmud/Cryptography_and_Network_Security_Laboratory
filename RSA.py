def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

p = 17
q = 11
n = p * q                # 187
phi = (p - 1) * (q - 1) # 160

e = 7
while gcd(e, phi) != 1:
    e += 1

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

def encrypt(msg):
    if isinstance(msg, int):
        return pow(msg, e, n)
    return [pow(ord(ch), e, n) for ch in msg]

def decrypt(cipher):
    if isinstance(cipher, int):
        return pow(cipher, d, n)
    return "".join(chr(pow(c, d, n)) for c in cipher)

message = input("Enter message: ")
if message.isdigit():
    message = int(message)

encrypted = encrypt(message)
print("Encrypted:", encrypted)
decrypted = decrypt(encrypted)
print("Decrypted:", decrypted)