import numpy as np
import random

def UCL(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def binary(a,b,n):
    f=1
    b_bin=bin(b)[2:]
    a=a%n
    for bit in b_bin:
        f=(f*f)%n
        if bit =='1':
            f=(f*a)%n
    return f
def ex_clit(a,b):
    if(UCL(a,b)!=1):
        return None
    r0,r1=b,a
    x0,x1=0,1
    y0,y1=1,0
    while r1!=1:
        q=r0//r1
        r0,r1=r1,r0%r1
        x0,x1=x1,x0-q*x1
        y0,y1=y1,y0-q*y1
    if x1<0:
        x1+=b
    return x1

#ma hoa caesar
def chuyen_chu_thanh_so_CC(c):
    if c.isupper():
        return ord(c)-ord('A')
    else:
        return ord(c)-ord('a')    # ord= ham chuyen ki tu thanh ma ascii
def chuyen_so_thanh_chu_CC(pos, is_upper):
    base=ord('A') if is_upper else ord('a')
    return chr((pos%26)+base)
def Caesar(text,key):
    ketqua=""
    for c in text:
        if c.isalpha():
            pos=chuyen_chu_thanh_so_CC(c)
            new_pos=(pos+key)%26
            ketqua+=chuyen_so_thanh_chu_CC(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def de_Caesar(text,key):
    return Caesar(text,-key)

# text="HUHU83838"
# key=7
# mahoa=Caesar(text,key)
# print(mahoa)
# print(de_Caesar(mahoa,key))

# ma hoa affine
def chuyen_so_thanh_chu_AF(c):
    base=ord('A') if c.isupper() else ord('a')
    return ord(c)-base
def chuyen_chu_thanh_so_AF(pos, is_upper):
    base=ord('A') if is_upper else ord('a')
    return chr((pos%26)+base)
def AFFINE(text,a,b):
    ketqua=""
    for c in text:
        if c.isalpha():
            pos=chuyen_so_thanh_chu_AF(c)
            new_pos=(a*pos+b)%26
            ketqua+=chuyen_chu_thanh_so_AF(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def de_AFFINE(text,a,b):
    ketqua=""
    a_inv=ex_clit(a,26)
    for c in text:
        if c.isalpha():
            pos=chuyen_so_thanh_chu_AF(c)
            new_pos=a_inv*(pos-b)%26
            ketqua+=chuyen_chu_thanh_so_AF(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua

# text="LONG4u9eh8w"
# a=9
# b=8
# mahoa=AFFINE(text,a,b)
# print(mahoa)
# giaima=de_AFFINE(mahoa,a,b)
# print(giaima)

#HILL
def chuyen_chu_thanh_so_HILL(c):
    return ord(c.upper())-ord('A')
def chuyen_so_thanh_chu_HILL(pos):
    return chr((pos%26)+ord('A'))
def HILL(text,key):
    if(len(text)%2!=0):
        text+='X'
    ketqua=""
    for i in range(0,len(text),2):
        vec=[chuyen_chu_thanh_so_HILL(text[i]),chuyen_chu_thanh_so_HILL(text[i+1])]
        tich=np.dot(vec,key)%26
        ketqua+=chuyen_so_thanh_chu_HILL(tich[0])+chuyen_so_thanh_chu_HILL(tich[1])
    return ketqua
def nghich_dao_ma_tran(key):
    det=int(round(np.linalg.det(key)))
    inv_det=None
    det_mod=det%26
    for i in range(1,26):
        if(det_mod*i)%26==1:
            inv_det=i
            break
    if inv_det is None:
        raise ValueError("Ma trận không khả nghịch modulo 26")
    ma_tran=np.array([[key[1][1],-key[0][1]],[-key[1][0],key[0][0]]])
    ma_tran=ma_tran%26
    return (inv_det*ma_tran)%26
def de_HILL(text,key):
    k_inv=nghich_dao_ma_tran(key)
    return HILL(text,k_inv)

text = "VANTUGHH7388lksdnkjsns"
key = np.array([[3, 3],[2, 5]])  # Hợp lệ vì gcd(det, 26) = 1

mahoa = HILL(text, key)
giaima = de_HILL(mahoa, key)

print("Mã hóa HILL:", mahoa)
print("Giải mã HILL:", giaima)
#RSA
import random as rd
def ktra_SNT(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i!=0:
            return False
    return True
def tao_P(min, max):
    while True:
        ran=rd.randint(min,max)
        if(ktra_SNT(ran)):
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
    key=rd.randint(2,p-2)
    if UCL(p,key)!=1:
        key=rd.randint(2,p-2)
    return key
def El_GAMAL(message,p,a,y):
    ketqua=[]
    for c in message:
        m=ord(c)
        k=gen_key(p)
        K=binary(y,k,p)
        C1=binary(a,k,p)
        C2=(K*m)%p
        ketqua.append((C1,C2))
    return ketqua
def DE_EL(cipher,p,x):
    text=''
    for C1,C2 in cipher:
        K=binary(C1,x,p)
        k_inv=pow(K,-1,p)
        message=(C2*k_inv)%p
        text+=chr(message)
    return text

p=tao_P(1000,10000)
a=2
x=gen_key(p)
y=binary(a,x,p)
message="haha"
c=El_GAMAL(message,p,a,y)
print(c)
d=DE_EL(c,p,x)
print(d)


















# def UCL(a,b):
#     while b!=0:
#         a,b=b,a%b
#     return a

# tim phan tu nghich dao
# def ex_clit(a,b):
#     if UCL(a,b)!=1:
#         return None
#     r0,r1=b,a
#     x0,x1=0,1
#     y0,y1=1,0
#     while r1!=0:
#         q=r0//r1
#         r0,r1=r1,r0%r1
#         x0,x1=x1,x0-q*x1
#         y0,y1=y1,y0-q*y1
#     if x0<0:
#         x0+=b
#     return x0
# # thuat toan a^b mod n
# def binary(a,b,n):
#     f=1
#     a=a%n
#     b_bin=bin(b)[2:]
#     for bit in b_bin:
#         f=(f*f)%n
#         if bit =='1':
#             f=(f*a)%n
#     return f
# # he ma caesar
# def chuyen_so_thanh_chu(c):
#     if c.isupper():
#         return ord(c)-ord('A')
#     else:
#         return ord(c)-ord('a')
# def chuyen_chu_thanh_so(pos, is_upper):
#     base = ord('A') if is_upper else ord('a')
#     return chr((pos%26)+base)
# def Caesar(text,k):
#     ketqua=""
#     for c in text:
#         if c.isalpha():
#             pos=chuyen_so_thanh_chu(c)
#             new_pos=(pos+k)%26
#             ketqua+=chuyen_chu_thanh_so(new_pos,c.isupper())
#         else:
#             ketqua+=c
#     return ketqua
# def de_Caesar(text,k):
#     return Caesar(text,-k)
# #affine
# def chuyen_chu(c):
#     base= ord('A') if c.isupper() else ord('a')
#     return ord(c)-base
# def chuyen_so(pos,is_upper):
#     base= ord('A') if is_upper else ord('a')
#     return chr((pos%26)+base)
# def AFFINE(text,a,b):
#     ketqua=""
#     for c in text:
#         if c.isalpha():
#             pos=chuyen_chu(c)
#             new_pos=(a*pos+b)%26
#             ketqua+=chuyen_so(new_pos,c.isupper())
#         else:
#             ketqua+=c
#     return ketqua
# def De_affine(text,a,b):
#     ketqua=""
#     a_inv=ex_clit(a,26)
#     if a_inv is None:
#         raise ValueError("a không có nghịch đảo modulo 26")
#     for c in text:
#         if c.isalpha():
#             pos=chuyen_chu(c)
#             new_pos=(a_inv*(pos-b))%26
#             ketqua+=chuyen_so(new_pos,c.isupper())
#         else:
#             ketqua+=c
#     return ketqua

# text = "HelloWorld"
# a = 5  # Chọn a sao cho gcd(a,26)=1 (ví dụ: 1, 3, 5, 7, 9, 11, ...)
# b = 8

# mahoa = AFFINE(text, a, b)
# giaima = De_affine(mahoa, a, b)

# print("Mã hóa:", mahoa)
# print("Giải mã:", giaima)

# #HILL
# def chuyen_chu_H(c):
#     return ord(c.upper()) - ord('A')

# def chuyen_so_H(pos):
#     return chr((pos % 26) + ord('A'))

# def HILL(text, key):
#     if len(text) % 2 != 0:
#         text += 'X'
#     ketqua = ""
#     for i in range(0, len(text), 2):
#         vec = [chuyen_chu_H(text[i]), chuyen_chu_H(text[i+1])]
#         tich = np.dot(key, vec) % 26
#         ketqua += chuyen_so_H(tich[0]) + chuyen_so_H(tich[1])
#     return ketqua

# def nghich_dao_ma_tran(key):
#     det = int(round(np.linalg.det(key)))  # tính định thức
#     det_mod = det % 26

#     # tìm nghịch đảo modulo 26 của định thức
#     inv_det = None
#     for i in range(1, 26):
#         if (det_mod * i) % 26 == 1:
#             inv_det = i
#             break
#     if inv_det is None:
#         raise ValueError("Ma trận không khả nghịch modulo 26")

#     # tìm ma trận phụ hợp (adjugate matrix)
#     adj = np.array([[key[1][1], -key[0][1]],
#                     [-key[1][0], key[0][0]]])
#     adj = adj % 26
#     return (inv_det * adj) % 26

# def de_HILL(text, key):
#     k_inv = nghich_dao_ma_tran(key)
#     return HILL(text, k_inv)


# text = "VANTUGHH"
# key = np.array([[3, 3],[2, 5]])  # Hợp lệ vì gcd(det, 26) = 1

# mahoa = HILL(text, key)
# giaima = de_HILL(mahoa, key)

# print("Mã hóa HILL:", mahoa)
# print("Giải mã HILL:", giaima)

# #RSA
# def tao_khoa():
#     p=19
#     q=11
#     n=p*q
#     phi=(p-1)*(q-1)
#     e=0
#     for e in range(2,phi):
#         if UCL(e,phi)==1:
#             break
#     d=ex_clit(e,phi)
#     return e,d,n
# def RSA(m):
#     e,d,n=tao_khoa()
#     c =binary(m,e,n)
#     return c,d,n
# def de_RSA(c,d,n):
#     return binary(c,d,n)

# m=14
# c,d,n=RSA(m)
# print(" ban ma : ",c)
# print(" giai ma : ",de_RSA(c,d,n))
# # el gamal
# def gen_khoa(p):
#     key=random.randint(2,p-2)
#     while UCL(key,p)!=1:
#         key=random.randint(2,p-2)
#     return key
# def El_gamal(m,a,p,x):
#     k = gen_khoa(p)
#     y=binary(a,x,p)
#     K=binary(y,k,p)
#     C1=binary(a,k,p)
#     C2=(K*m)%p
#     return (C1,C2)
# def de_EL(C1,C2,x,p):
#     K= binary(C1,x,p)
#     K_inv=ex_clit(K,p)
#     m=(C2*K_inv)%p
#     return m

# text = "HELLO"
# a = 2
# p = 467
# x = 127  # private key
# mahoa=[]
# for c in text:
#     m=ord(c)
#     C1,C2=El_gamal(m,a,p,x)
#     mahoa.append((C1,C2))

# giaima = ""
# for C1, C2 in mahoa:
#     m = de_EL(C1, C2, x, p)
#     giaima += chr(m)

# print("Mã hóa:", mahoa)
# print("Giải mã:", giaima)