def t2n(t): return [ord(c)-65 for c in t.upper() if c.isalpha()]
def n2t(n): return ''.join(chr(i+65) for i in n)

def mod_inv(a,m):
    for i in range(1,m):
        if (a*i)%m==1: return i

def inv_key(k):
    d = (k[0][0]*(k[1][1]*k[2][2]-k[1][2]*k[2][1])
        -k[0][1]*(k[1][0]*k[2][2]-k[1][2]*k[2][0])
        +k[0][2]*(k[1][0]*k[2][1]-k[1][1]*k[2][0])) % 26
    invd = mod_inv(d,26)

    adj = [
        [k[1][1]*k[2][2]-k[1][2]*k[2][1], -(k[0][1]*k[2][2]-k[0][2]*k[2][1]), k[0][1]*k[1][2]-k[0][2]*k[1][1]],
        [-(k[1][0]*k[2][2]-k[1][2]*k[2][0]), k[0][0]*k[2][2]-k[0][2]*k[2][0], -(k[0][0]*k[1][2]-k[0][2]*k[1][0])],
        [k[1][0]*k[2][1]-k[1][1]*k[2][0], -(k[0][0]*k[2][1]-k[0][1]*k[2][0]), k[0][0]*k[1][1]-k[0][1]*k[1][0]]
    ]
    return [[(invd*adj[i][j])%26 for j in range(3)] for i in range(3)]

def process(text, k):
    nums = t2n(text)
    while len(nums)%3: nums.append(23)

    res=[]
    for i in range(0,len(nums),3):
        x,y,z = nums[i:i+3]
        for row in k:
            res.append((row[0]*x + row[1]*y + row[2]*z) % 26)
    return n2t(res)

# Key
k = [[6,24,1],[13,16,10],[20,17,15]]

msg = input("Enter message: ")

c = process(msg, k)
print("Encrypted:", c)

p = process(c, inv_key(k))
print("Decrypted:", p)