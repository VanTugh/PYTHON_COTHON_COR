import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang
def phan_vung(array,left,right):
    moc = array[right]
    i = left-1
    for j in range(left, right):
        if(array[j]<moc):
            i=i+1
            array[i],array[j]=array[j],array[i]
    array[i+1],array[right]=array[right],array[i+1]
    return i+1

def quick_sort(array, left,right):
     if left<right:
         pi=phan_vung(array,left,right)
         quick_sort(array,left,pi-1)
         quick_sort(array,pi+1,right)


def main():
    new_arr = array()
    print("Mảng ban đầu là:", new_arr)
    quick_sort(new_arr, 0, len(new_arr) - 1)
    print("Mảng sau khi Quick Sort:", new_arr)

if __name__ == "__main__":
    main()