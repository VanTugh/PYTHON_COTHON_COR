class NganXep:
    # stack
    def __init__(self):
        self.danh_sach = []
    def check_empty(self):
        return len(self.danh_sach) == 0
    def __str__(self):
        kq = 'Ngan xep ['
        stt = 0
        for x in self.danh_sach:
            stt += 1
            if stt == 1:
                kq += str(x)
            else:
                kq += ' -> ' + str(x)
        kq += ']'
        return kq

    def push(self,value):
        self.danh_sach.insert(0,value)
    def pop(self):
        if self.check_empty():
            return None
        else:
            return self.danh_sach.pop(0)
# class
if __name__ == "__main__":
    NganXep = NganXep()
    print(NganXep)
    print('----- Day vao -----')
    for i in range(1,6):
        print(f'* Day vao {i}')
        NganXep.push(i)
        print(NganXep)
    print(' - - - - - lay ra - - - - -')
    while not NganXep.check_empty():
        gt = NganXep.pop()
        print(f'* lay ra -> {gt}')
        print(NganXep)