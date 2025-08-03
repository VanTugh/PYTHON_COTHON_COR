import random

def array():
    mang = []
    for i in range(1, 20):
        num = random.randint(0, 100)
        mang.append(num)
    return mang

def binary_search(array, x):
    left = 0
    right = len(array) - 1
    while left <= right:
        mid = (left + right) // 2
        if array[mid] == x:
            return mid  
        elif array[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def main():
    x = int(input("Nhập vào giá trị cần tìm: "))
    new_a = array()
    print("Mảng ban đầu:", new_a)

    new_a.sort()  
    print("Mảng sau khi sắp xếp:", new_a)

    index = binary_search(new_a, x)
    if index != -1:
        print(f"Vị trí của {x} là: {index}")
    else:
        print("Không tìm thấy phần tử.")

if __name__ == "__main__":  
    main()
