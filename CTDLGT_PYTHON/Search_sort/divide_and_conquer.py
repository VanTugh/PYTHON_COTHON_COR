import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang
def divide_conquer(array):
    if len(array)>1:
        giua = len(array)//2
        left=array[0:giua]
        right=array[giua:]
        divide_conquer(left)
        divide_conquer(right)
        i=j=k=0
        while i<len(left) and j<len(right):
            if left[i]<right[j]:
                array[k]=left[i]
                i=i+1
            else:
                array[k]=right[j]
                j=j+1
            k=k+1
        
        while i<len(left):
            array[k]=left[i]
            i=i+1
            k=k+1
        
        while j<len(right):
            array[k]=right[j]
            j=j+1
            k=k+1
def main():
    new_arr=array()
    print("mang ban dau la : ", new_arr)
    divide_conquer(new_arr)
    print(new_arr)


if __name__ == "__main__":
    main()
