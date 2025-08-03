import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang
def hoare_partition(arr, low, high):
    pivot = arr[low]
    i = low - 1
    j = high + 1
    while True:
        i += 1
        while arr[i] < pivot:
            i += 1
        j -= 1
        while arr[j] > pivot:
            j -= 1
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]

def quick_sort_hoare(arr, low, high):
    if low < high:
        pi = hoare_partition(arr, low, high)
        quick_sort_hoare(arr, low, pi)
        quick_sort_hoare(arr, pi + 1, high)
def main():
    new_arr = array()
    print("Mảng ban đầu là:", new_arr)
    quick_sort_hoare(new_arr, 0, len(new_arr) - 1)
    print("Mảng sau khi Quick Sort:", new_arr)

if __name__ == "__main__":
    main()