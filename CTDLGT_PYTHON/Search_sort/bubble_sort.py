import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang

def bubble_sort(arra):
    n = len(arra)
    for i in range(n):
        for j in range(0,n-i-1):
            if(arra[j]>arra[j+1]):
                arra[j],arra[j+1]=arra[j+1],arra[j]

def main():
    new_arr=array()
    print("mang ban dau la : ", new_arr)
    bubble_sort(new_arr)
    print(new_arr)
if __name__ == "__main__":
    main()
