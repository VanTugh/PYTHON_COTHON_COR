import numpy as np

def NUMPY():
    arr = np.array([1,2,3,4,5])
    arr_new= np.array([2,3,4,5,6])
    tich = np.dot(arr,arr_new)
    print("ket qua la :" ,tich)
def check_dimenson():
    arr = np.array([1, 2, 3, 4], ndmin=5)
    print(arr)
    print('number of dimensions :', arr.ndim)
if __name__ == "__main__":
    NUMPY()
    check_dimenson()
n1=np.arange(3)+5
print(n1)
