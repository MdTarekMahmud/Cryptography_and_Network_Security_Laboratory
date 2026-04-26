# Convert text ↔ numbers
def t2n(t):
    return [ord(c)-65 for c in t.upper() if c.isalpha()]

def n2t(n):
    return ''.join(chr(i+65) for i in n)

# Modular inverse
def mod_inv(a, m):
    for i in range(1, m):
        if (a*i) % m == 1:
            return i

# Inverse of 2x2 matrix
def inv_key(k):
    a,b = k[0]
    c,d = k[1]
    det = (a*d - b*c) % 26
    inv_det = mod_inv(det, 26)

    return [[ d*inv_det % 26, -b*inv_det % 26],
            [-c*inv_det % 26,  a*inv_det % 26]]

# Encrypt
def encrypt(msg, k):
    nums = t2n(msg)
    if len(nums)%2: nums.append(23)  # pad X

    res = []
    for i in range(0,len(nums),2):
        x,y = nums[i], nums[i+1]
        res.append((k[0][0]*x + k[0][1]*y) % 26)
        res.append((k[1][0]*x + k[1][1]*y) % 26)
    return n2t(res)

# Decrypt
def decrypt(c, k):
    ik = inv_key(k)
    nums = t2n(c)

    res = []
    for i in range(0,len(nums),2):
        x,y = nums[i], nums[i+1]
        res.append((ik[0][0]*x + ik[0][1]*y) % 26)
        res.append((ik[1][0]*x + ik[1][1]*y) % 26)
    return n2t(res)


# 🔽 Run
key = [[3,3],
       [2,5]]

msg = input("Enter message: ")

c = encrypt(msg, key)
print("Encrypted:", c)

p = decrypt(c, key)
print("Decrypted:", p)