def encrypt(text, r):
    fence = [''] * r
    rail, step = 0, 1

    for ch in text:
        fence[rail] += ch
        rail += step
        if rail == 0 or rail == r - 1:
            step *= -1

    return ''.join(fence)


def decrypt(cipher, r):
    fence = [[''] * len(cipher) for _ in range(r)]
    rail, step = 0, 1

    # mark zigzag
    for i in range(len(cipher)):
        fence[rail][i] = '*'
        rail += step
        if rail == 0 or rail == r - 1:
            step *= -1

    # fill
    idx = 0
    for i in range(r):
        for j in range(len(cipher)):
            if fence[i][j] == '*':
                fence[i][j] = cipher[idx]
                idx += 1

    # read
    res = ""
    rail, step = 0, 1
    for i in range(len(cipher)):
        res += fence[rail][i]
        rail += step
        if rail == 0 or rail == r - 1:
            step *= -1

    return res


# run
t = input("Text: ")
r = int(input("Rails: "))

c = encrypt(t, r)
print("Encrypted:", c)
print("Decrypted:", decrypt(c, r))