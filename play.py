def matrix(key):
    key = key.upper().replace("J","I")
    s = ""
    for c in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c not in s and c.isalpha():
            s += c
    return [list(s[i:i+5]) for i in range(0,25,5)]

def pos(m, c):
    for i in range(5):
        for j in range(5):
            if m[i][j] == c:
                return i,j

def prepare(t):
    t = t.upper().replace("J","I")
    res = ""
    i = 0
    while i < len(t):
        a = t[i]
        b = t[i+1] if i+1 < len(t) else "X"
        if a == b:
            res += a + "X"
            i += 1
        else:
            res += a + b
            i += 2
    if len(res)%2: res += "X"
    return res

def encrypt(t, m):
    t = prepare(t)
    out = ""
    for i in range(0,len(t),2):
        a,b = t[i],t[i+1]
        r1,c1 = pos(m,a)
        r2,c2 = pos(m,b)
        if r1==r2:
            out += m[r1][(c1+1)%5] + m[r2][(c2+1)%5]
        elif c1==c2:
            out += m[(r1+1)%5][c1] + m[r1][(c1+1)%5]
        else:
            out += m[r1][c2] + m[r2][c1]
    return out

def decrypt(t, m):
    out = ""
    for i in range(0,len(t),2):
        a,b = t[i],t[i+1]
        r1,c1 = pos(m,a)
        r2,c2 = pos(m,b)
        if r1==r2:
            out += m[r1][(c1-1)%5] + m[r2][(c2-1)%5]
        elif c1==c2:
            out += m[(r1-1)%5][c1] + m[(r2-1)%5][c2]
        else:
            out += m[r1][c2] + m[r2][c1]
    return out

# Run
k = input("Key: ")
m = matrix(k)
msg = input("Message: ")

c = encrypt(msg, m)
print("Encrypted:", c)
print("Decrypted:", decrypt(c, m))