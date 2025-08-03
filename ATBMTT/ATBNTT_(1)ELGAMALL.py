import random as rd

def ktra_SNT(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def tao_P(min, max):
    while True:
        ran = rd.randint(min, max)
        if ktra_SNT(ran):
            return ran

def UCL(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def binary(a, b, n):
    f = 1
    a = a % n
    b_bin = bin(b)[2:]
    for bit in b_bin:
        f = (f * f) % n
        if bit == '1':
            f = (f * a) % n
    return f

def gen_key(p):
    while True:
        key = rd.randint(2, p - 2)
        if UCL(p, key) == 1:
            return key

def El_GAMAL(message, p, a, y):
    ketqua = []
    for c in message:
        m = ord(c)
        k = gen_key(p)
        K = binary(y, k, p)
        C1 = binary(a, k, p)
        C2 = (K * m) % p
        ketqua.append((C1, C2))
    return ketqua

def DE_EL(cipher, p, x):
    text = ''
    for C1, C2 in cipher:
        K = binary(C1, x, p)
        k_inv = pow(K, -1, p)
        m = (C2 * k_inv) % p
        text += chr(m)
    return text

# Main
p = tao_P(1000, 10000)
a = 2
x = gen_key(p)
y = binary(a, x, p)
message = "haha"
c = El_GAMAL(message, p, a, y)
print("Khóa công khai y:", y)
print("Bản mã:", c)
d = DE_EL(c, p, x)
print("Giải mã:", d)
