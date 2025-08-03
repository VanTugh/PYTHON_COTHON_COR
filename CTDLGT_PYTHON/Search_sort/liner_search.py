# Tìm kiếm tuyến tính
# viết chương trình sản sinh ngẫu nhiên 1 danh sách gồm 20 số nguyên . Nhập vào giá trị x cần tìm , đưa ra vị trí
import random
def array():
    mang = []
    for i in range(0,21):
        number = random.randint(0,100)
        mang.append(number)
    return mang
def liner_search(array, x):
    length = len(array)
    for i in range(length):
        if array[i]==x:
            return i
    return -1
def main():
    x = int(input(" nhap vao gia tri can tim : "))
    mang = array()
    index=liner_search(mang,x)
    if index!=-1:
        print(f" vi tri cua {x} la : ", index)
    else:
        print(" khong tim thay nha")
    print(mang)

if __name__ == "__main__":
    main()