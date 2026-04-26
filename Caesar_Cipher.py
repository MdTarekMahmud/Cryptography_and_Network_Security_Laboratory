def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            # Preserve case
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    
    return result


def decrypt(text, shift):
    # Decryption is just encryption with negative shift
    return encrypt(text, -shift)

message = "helloworld" #input("Inter Message: ")
shift = 3

encrypted = encrypt(message, shift)
decrypted = decrypt(encrypted, shift)
print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)


# def encrypt(text, shift):
#     text = text.upper()
#     return "".join(
#         chr((ord(t) - 65 + shift) % 26 + 65) if t.isalpha() else t
#         for t in text
#     )


# def decrypt(cipher, shift):
#     return "".join(
#         chr((ord(c) - 65 - shift) % 26 + 65) if c.isalpha() else c
#         for c in cipher
#     )


# # run
# t = input("Text: ")
# s = int(input("Shift: "))

# c = encrypt(t, s)
# print("Encrypted:", c)
# print("Decrypted:", decrypt(c, s))