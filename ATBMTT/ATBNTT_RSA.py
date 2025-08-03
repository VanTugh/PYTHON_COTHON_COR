import random as rd
def ktra_SNT(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def sinh_so(minn, maxx):
    while True:
        num=rd.randint(minn, maxx)
        if ktra_SNT(num):
            return num
def UCL(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def ex_clit(a,b):
    if UCL(a,b)!=1:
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
def binary(a,b,n):
    f=1
    a=a%n
    b_bin=bin(b)[2:]
    for bit in b_bin:
        f=(f*f)%n
        if bit=='1':
            f=(f*a)%n
    return f
def tao_khoa():
    minn=1000
    maxx=10000
    p=sinh_so(minn,maxx)
    q=sinh_so(minn,maxx)
    while p==q:
        q=sinh_so(minn,maxx)
    n=p*q
    phi=(p-1)*(q-1)
    e=0
    for e in range(2,phi):
        if(UCL(e,phi)==1):
            break
    d=ex_clit(e,phi)
    return e,d,n
def RSA(text,e,n):
    return [binary(ord(c),e,n) for c in text]
def de_RSA(giai_ma, d,n):
    return ''.join([chr(binary(c,d,n)) for c in giai_ma])

# e,d,n=tao_khoa()
# text="nguyen van tung haha1234"
# mahoa=RSA(text,e,n)
# print(mahoa)
# print(de_RSA(mahoa,d,n))

def sinh_khoa(p):
    while True:
        key=rd.randint(2,p-2)
        if UCL(p,key)==1:
            return key
def EL_GAMAL(text,p,a,y):
    ketqua=[]
    for c in text:
        m=ord(c)
        k=sinh_khoa(p)
        K=binary(y,k,p)
        C1=binary(a,k,p)
        C2=(K*m)%p
        ketqua.append((C1,C2))
    return ketqua
def de_ELGAMAL(cipher,p,x):
    text=''
    for C1,C2 in cipher:
        K=binary(C1,x,p)
        K_inv=pow(K,-1,p)
        m=(C2*K_inv)%p
        text+=chr(m)
    return text


p=sinh_so(1000,10000)
a=2
x=sinh_khoa(p)
y=binary(a,x,p)
text="hihi1234"
ketqua=EL_GAMAL(text,p,a,y)
print(ketqua)
print(de_ELGAMAL(ketqua,p,x))