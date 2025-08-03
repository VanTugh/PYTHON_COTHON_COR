import numpy as np
import random
def UCL(a,b):
    while b!=0:
        a,b=b,a%b
    return a

# tim phan tu nghich dao bang euclit mo rong
def ex_clit(a,b):
    if UCL(a,b)!=1:
        return None
    r0,r1=b,a
    x0,x1=0,1
    y0,y1=1,0
    while r1!=0:
        q=r0//r1
        r0,r1=r1,r0%r1
        x0,x1=x1,x0-q*x1
        y0,y1=y1,y0-q*y1
    if x0<0:
        x0+=b
    return x0
# thuat toan a^b mod n
def binary(a,b,n):
    f=1
    a=a%n
    b_bin=bin(b)[2:]
    for bit in b_bin:
        f=(f*f)%n
        if bit=='1':
            f=(f*a)%n
    return f
# he ma Caesar
def chuyen_chu_thanh_so(c):
    if c.isupper():
        return ord(c)-ord('A')
    else:
        return ord(c)-ord('a')
def chuyen_so_thanh_chu(pos, is_upper):
    base= ord('A') if is_upper else ord('a')
    return chr((pos % 26)+base)
def Caesar(text,k):
    ketqua=""
    for c in text:
        if c.isalpha():
            pos=chuyen_chu_thanh_so(c)
            new_pos=(pos+k)%26
            ketqua+=chuyen_so_thanh_chu(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def Caesar_GM(text,k):
    return Caesar(text,-k)
# affine
def chuyen_chu(c):
    base=ord('A') if c.isupper() else ord('a')
    return ord(c)-base
def chuyen_so(pos,is_upper):
    base=ord('A') if is_upper else ord('a')
    return chr((pos%26)+base)
def AFFINE(text,a,b):
    ketqua=""
    for c in text:
        if c.isalpha():
            pos=chuyen_chu(c)
            new_pos=(a*pos+b)%26
            ketqua+=chuyen_so(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def de_AFFINE(text,a,b):
    ketqua=""
    a_inv=ex_clit(a,26)
    for c in text:
        if c.isalpha():
            pos=chuyen_chu(c)
            new_pos=(a_inv*(pos-b))%26
            ketqua+=chuyen_so(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
print(Caesar("Hello World", 3))        # Khoor Zruog
print(Caesar_GM("Khoor Zruog", 3))     # Hello World

print(AFFINE("VTVT", 5, 8))           
print(de_AFFINE("JZJZ", 5, 8))        

print(binary(3, 13, 17))               # 12
print(ex_clit(5, 26))                  # 21 vì 5*21 mod 26 = 1
# HILL
def chuyen_chu_H(c):
    return ord(c.upper())-ord('A')
def chuyen_so_H(n):
    return chr(n%26+ord('A'))
def HILL(text,key):
    if len(text)%2!=0:
        text+='X'
    ketqua=""
    for i in range(0,len(text),2):
        vec=[chuyen_chu_H(text[i]),chuyen_chu_H(text[i+1])]
        tich= np.dot(key,vec)%26
        ketqua+=chuyen_so_H(tich[0])+chuyen_so_H(tich[1])
    return ketqua
def nghich_dao_ma_tran(key):
    det = int(round(np.linalg.det(key)))
    inv_det=None
    det_mod=det %26
    for i in range(1,26):
        if(det_mod*i)%26==1:
            inv_det=i
            break
    if inv_det is None:
        raise ValueError("Ma trận không khả nghịch modulo 26")
    adj=np.array[[key[1][1],-key[0][1]],[-key[1][0],key[0][0]]]
    adj=adj%26
    return (inv_det*adj)%26
def giai_ma_HILL(text, key):
    k_inv=nghich_dao_ma_tran(key)
    return HILL(text,k_inv)
#RSA
def tao_khoa():
    p=19
    q=11
    n=p*q
    phi=(p-1)*(q-1)
    e=0
    for e in range(2,phi):
        if UCL(e,phi)==1:
            break
    d=ex_clit(e,phi)
    return e,d,n
def RSA(m,e,n):
    return binary(m,e,n)
def DE_RSA(c,d,n):
    return binary(c,d,n)
# EL GAMAL
def gen_khoa(p):
    key=random.randint(2,p-2)
    while UCL(key,p)!=1:
        key=random.randint(2,p-2)
    return key
def EL(m, a, p, x):  # m là số nguyên (1 ký tự)
    k = gen_khoa(p)
    y = binary(a, x, p)        # y = a^x mod p
    K = binary(y, k, p)        # K = y^k mod p
    C1 = binary(a, k, p)       # C1 = a^k mod p
    C2 = (K * m) % p
    return (C1, C2)
def DE_EL(C1, C2, x, p):
    K = binary(C1, x, p)
    K_inv = ex_clit(K, p)
    m = (C2 * K_inv) % p
    return m
text = "HELLO"
a = 2
p = 467
x = 127  # private key

# Mã hóa từng ký tự
mahoa = []
for c in text:
    m = ord(c)  # chuyển thành số
    C1, C2 = EL(m, a, p, x)
    mahoa.append((C1, C2))

# Giải mã từng ký tự
giaima = ""
for C1, C2 in mahoa:
    m = DE_EL(C1, C2, x, p)
    giaima += chr(m)

print("Mã hóa:", mahoa)
print("Giải mã:", giaima)

