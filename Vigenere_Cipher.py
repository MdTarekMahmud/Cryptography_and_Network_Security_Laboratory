def generate_key(text, key):
    key = key.upper()
    res, j = "", 0
    for ch in text:
        if ch.isalpha():
            res += key[j % len(key)]
            j += 1
        else:
            res += ch
    return res


def encrypt(text, key):
    text = text.upper()
    key = generate_key(text, key)
    return "".join(
        chr((ord(t)-65 + ord(k)-65) % 26 + 65) if t.isalpha() else t
        for t, k in zip(text, key)
    )


def decrypt(cipher, key):
    key = generate_key(cipher, key)
    return "".join(
        chr((ord(c)-65 - (ord(k)-65)) % 26 + 65) if c.isalpha() else c
        for c, k in zip(cipher, key)
    )


# run
t = input("Text: ")
k = input("Key: ")

c = encrypt(t, k)
print("Encrypted:", c)
print("Decrypted:", decrypt(c, k))