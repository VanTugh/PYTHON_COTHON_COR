import random as rd
def ktra_SNT(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def sinh_so(min,max):
    while True:
        num=rd.randint(min,max)
        if ktra_SNT(num):
            return num
def UCL(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def binary(a,b,n):
    f=1
    a=a%n
    b_bin=bin(b)[2:]
    for bit in b_bin:
        f=(f*f)%n
        if bit =='1':
            f=(f*a)%n
    return f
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
def tao_khoa():
    min=1000
    max=10000
    p=sinh_so(min,max)
    q=sinh_so(min,max)
    while p==q:
        q=sinh_so(min,max)
    n=p*q
    phi=(p-1)*(q-1)
    e=0
    for e in range(2,phi):
        if UCL(e,phi)==1:
            break
    d=ex_clit(e,phi)
    return e,d,n
def RSA(text,e,n):
    return [binary(ord(c),e,n) for c in text]
def de_RSA(cipher,d,n):
    return ''.join([chr(binary(c,d,n)) for c in cipher])

e,d,n=tao_khoa()
text="haha1234"
ma_hoa=RSA(text,e,n)
print(ma_hoa)
print(de_RSA(ma_hoa,d,n))

# caesar
def chuyen_chu_thanh_so(c):
    if c.isupper():
        return ord(c)-ord('A')
    else:
        return ord(c)-ord('a')
def chuyen_so_thanh_chu(pos,is_upper):
    base=ord('A') if is_upper else ord('a')
    return chr((pos%26)+base)
def CAESAR(text,key):
    ketqua=''
    for c in text:
        if c.isalpha():
            pos=chuyen_chu_thanh_so(c)
            new_pos=(pos+key)%26
            ketqua+=chuyen_so_thanh_chu(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def de_CAESAR(cipher,key):
    return CAESAR(cipher,-key)

key=10
caesar=CAESAR(text,key)
print(caesar)
print(de_CAESAR(caesar,key))

def chuyen_chu_AFF(c):
    base=ord('A') if c.isupper() else ord('a')
    return ord(c)-base
def chuyen_so_AFF(pos,is_upper):
    base=ord('A') if is_upper else ord('a')
    return chr((pos%26)+base)
def AFFINE(text,a,b):
    ketqua=''
    for c in text:
        if c.isalpha():
            pos=chuyen_chu_AFF(c)
            new_pos=(pos*a+b)%26
            ketqua+=chuyen_so_AFF(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua
def de_AFFINE(cipher,a,b):
    ketqua=''
    a_int=ex_clit(a,26)
    for c in cipher:
        if c.isalpha():
            pos = chuyen_chu_AFF(c)
            new_pos=(a_int*(pos-b))%26
            ketqua+=chuyen_so_AFF(new_pos,c.isupper())
        else:
            ketqua+=c
    return ketqua

a=3
b=4
affine=AFFINE(text,a,b)
print(affine)
print(de_AFFINE(affine,a,b))