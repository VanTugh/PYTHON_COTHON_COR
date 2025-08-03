import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang
def insert_sort(a):
    n=len(a)
    for i in range(n):
        key=a[i]
        j=i-1
        while j>-1 and a[j]>key:
            a[j+1]=a[j]
            j=j-1
        a[j+1]=key
def main():
    new_arr=array()
    print("mang ban dau la : ", new_arr)
    insert_sort(new_arr)
    print(new_arr)
if __name__ == "__main__":
    main()

