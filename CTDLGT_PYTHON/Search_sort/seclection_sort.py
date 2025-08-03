import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang
def selection_sort(array):
    n=len(array)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if(array[j]<array[min_index]):
                array[j],array[min_index]=array[min_index],array[j]

def main():
    new_arr=array()
    print("mang ban dau la : ", new_arr)
    selection_sort(new_arr)
    print(new_arr)
if __name__ == "__main__":
    main()
