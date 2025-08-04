class SinhVien:
    def __init__(self, maSV, hoTen, namSinh, diemTK):
        self.maSV = maSV
        self.hoTen = hoTen
        self.namSinh = namSinh
        self.diemTK = diemTK
class Node:
    def __init__(self,sv):
        self.sv=sv
        self.next=None
class DanhSach:
    def __init__(self):
        self.head=None
    def check_empty(self):
        return self.head is None
    def themsinhvien(self):
        maSV=input(" nhap vao ma sinh vien : ")
        hoTen=input(" nhap vao ho ten : ")
        namSinh=int(input(" nhap vao nam sinh :"))
        diemTK= float(input(" nhap vao diem tong ket : "))
        return SinhVien(maSV,hoTen,namSinh,diemTK)
    def taodanhsachmoi(self):
        n= int(input(" nhap vao so luong sinh vien muon them : "))
        last=None
        for i in range(n):
            sv=self.themsinhvien()
            new_node= Node(sv)
            if self.head is None:
                self.head=new_node
            else:
                last.next=new_node
            last=new_node
    def in_tieu_de(self):
        print(f"{'Ma SV':<10}{'Ho ten':<20}{'Nam sinh':<15}{'Diem TK':<10}")
    def in_sinh_vien(self, sv):
        print(f"{sv.maSV:<10}{sv.hoTen:<20}{sv.namSinh:<15}{sv.diemTK:<10.2f}")
    def in_(self):
        self.in_tieu_de()
        P=self.head
        while P:
            self.in_sinh_vien(P.sv)
            P=P.next
    def dem_chieu_dai(self):
        dem=0
        P=self.head
        while P:
            P=P.next
            dem=dem+1
        return dem
    def hien_thi_diem_cao(self):
        P=self.head
        max=P.sv.diemTK
        while P:
            if(P.sv.diemTK>max):
                max=P.sv.diemTK
            P=P.next
        return max
    def chen_vao_vi_tri(self):
        k=int(input("nhap vao vi tri muon chen : "))
        print(" nhap vao thong tin sinh vien muon chen :")
        svmoi=self.themsinhvien()
        P=Node(svmoi)
        P.next=None
        if k<=1 and self.head is None:
            P.next=self.head
            self.head=P
        else:
            Q=self.head
            i=1
            while Q.next and i <k-1:
                Q=Q.next
                i=i+1
            P.next=Q.next
            Q.next=P
        print(" da them thanh cong !")
    def chen_cuoi(self, sv):
        P=Node(sv)
        P.next=None
        if self.check_empty():
            self.head=P
        else:
            Q=self.head
            while Q.next:
                Q=Q.next
            Q.next=P

    def theList(self):
        sv1 = SinhVien("001", "Nguyen Tung", 2005, 9)
        sv2 = SinhVien("002", "Shinichi Kudo", 2000, 8)
        sv3 = SinhVien("003", "Ran Mori", 2001, 6.5)
        sv4 = SinhVien("004", "Heiji Hattori", 2002, 7.2)
        sv5 = SinhVien("005", "Kazuha Toyama", 2000, 8.8)
        sv6 = SinhVien("006", "Sonoko Suzuki", 2003, 5.5)
        sv7 = SinhVien("007", "Ai Haibara", 2004, 9.5)
        sv8 = SinhVien("008", "Genta Kojima", 2003, 4.0)
        sv9 = SinhVien("009", "Mitsuhiko Tsuburaya", 2004, 6.0)
        sv10 = SinhVien("010", "Ayumi Yoshida", 2005, 7.0)

        self.chen_cuoi(sv1)
        self.chen_cuoi(sv2)
        self.chen_cuoi(sv3)
        self.chen_cuoi(sv4)
        self.chen_cuoi(sv5)
        self.chen_cuoi(sv6)
        self.chen_cuoi(sv7)
        self.chen_cuoi(sv8)
        self.chen_cuoi(sv9)
        self.chen_cuoi(sv10)        
    def hienthisinhvien2005(self):
        found = False
        Q=self.head
        while Q is not None:
            if Q.sv.namSinh==2005:
                if not found:
                    print("Đã tìm thấy sinh viên sinh năm 2005")
                    print("{:<10}{:<25}{:<10}{:<10}".format
                    ("MaSV", "Ho ten", "Nam sinh", "DiemTK"))
                found=True
                print("{:<10}{:<25}{:<10}{:<10}".format(
                Q.sv.maSV,Q.sv.hoTen,
                Q.sv.namSinh, Q.sv.diemTK
            ))
            Q=Q.next
        if not found:
            print("Không tìm thấy sinh viên nào sinh năm 2005")
    def xoa_dau(self):
        if self.head is not None:
            self.head=self.head.next
    def delete_maSV(self):
        maSV=input(" nhap vao ma sinh vien muon xoa : ")
        if self.head is None:
            return
        if self.head.sv.maSV==maSV:
            self.xoa_dau()
            return
        M= self.head
        while M.next is not None and M.next.sv.maSV !=maSV:
            M=M.next
        if M.next is None:
            print(" khong thay nha ")
            return 
        Q=M.next
        M.next=Q.next
        print("Đã xóa nút thành công!")
    def tim_sinh_vien_max(self):
        max_diem = self.head.sv.diemTK
        max_NODE = self.head
        P=self.head.next
        while P:
            if P.sv.diemTK > max_diem:
                max_diem=P.sv.diemTK
                max_NODE=P
            P=P.next
        return max_NODE
    def chen_truoc_MAX(self):
        max = self.tim_sinh_vien_max()
        pre=self.head
        while pre.next is not None and pre.next != max:
            pre=pre.next
        print(" nhap vao sinh vien chen truoc max")
        sv_moi= self.themsinhvien()
        P= Node(sv_moi)
        if max == self.head:
            max.next=self.head
            self.head=P
            return
        pre = self.head
        while pre.next is not None and pre.next != max:
            pre=pre.next
        P.next=pre.next
        pre.next=P
    def xoa_MAX(self):
        MAX= self.tim_sinh_vien_max()
        if(MAX==self.head):
            self.xoa_dau()
            return
        else:
            pre=self.head
            while pre.next is not None and pre.next != MAX:
                pre=pre.next
            pre.next=MAX.next
    def diem_TB(self):
        diemTB = 0
        dem = 0
        Duyet=self.head
        while Duyet :
            diemTB += Duyet.sv.diemTK
            dem=dem+1
            Duyet=Duyet.next
        return diemTB/dem
    def sap_chon(self):
        i = self.head
        while i is not None and i.next is not None:
            max=i
            j=i.next
            while j is not None:
                if j.sv.diemTK<max.sv.diemTK:
                    max=j
                j=j.next
            if max != i:
                i.sv, max.sv=max.sv,i.sv
            i=i.next
        print("Danh sach sinh vien sau khi sap chon la :")
        self.in_()
    def xoa_tat_ca_MAX(self):
        pre = None
        Duyet = self.head
        diem = self.tim_sinh_vien_max().sv.diemTK
        while Duyet :
            if Duyet.sv.diemTK == diem:
                if Duyet == self.head:
                    L=Duyet.next
                    Duyet = self.head
                else :
                    pre.next = Duyet.next
                    Duyet=pre.next
            else:
                pre=Duyet
                Duyet =Duyet.next
        print("Danh sach sinh vien sau khi xoa tat ca MAX la :")
        self.in_()
    def bb_sort(self):
        if self.head is None or self.head.next is None:
            return
        while True:
            swapp = False
            Q = self.head
            while Q.next:
                if Q.sv.diemTK > Q.next.sv.diemTK:
                    Q.sv, Q.next.sv = Q.next.sv, Q.sv
                    swapp = True
                Q = Q.next
            if not swapp:
                break  # Không có hoán đổi nào, đã sắp xếp xong
        print("Danh sach sinh vien sau khi sap noi bot la:")
        self.in_()
    def sap_chen(self):
        sorted = None
        curr = self.head
        while curr:
            nextN = curr.next
            if sorted is None or curr.sv.diemTK < sorted.sv.diemTK:
                curr.next=sorted
                sorted=curr
            else:
                temp = sorted
                while temp.next is not None and temp.next.sv.diemTK<curr.sv.diemTK:
                    temp=temp.next
                curr.next = temp.next
                temp.next=curr
            curr =nextN
        self.head=sorted
        print("Danh sach sinh vien sau khi sap chen la:")
        self.in_()



    def main():
        ds = DanhSach()
        # ds.taodanhsachmoi()
        ds.theList()
        print("Danh sach sinh vien:")
        ds.in_()
        length=ds.dem_chieu_dai()
        print("chieu dai danh sach : ",length)
        point = ds.hien_thi_diem_cao()
        print("diem la : ", point) 
        diem = ds.diem_TB()
        print("diem trung binh la : ",diem)
        # ds.bb_sort()
        ds.sap_chen()
        ds.chen_vao_vi_tri()
        print("Danh sach sinh vien sau khi chen la :")
        ds.in_()
        ds.xoa_tat_ca_MAX()
        ds.hienthisinhvien2005()
        ds.xoa_dau()
        print("Danh sach sinh vien sau khi xoa thu 1 la :")
        ds.in_()
        ds.delete_maSV()
        print("Danh sach sinh vien sau khi xoa la :")
        ds.in_()
        ds.chen_truoc_MAX()
        print("Danh sach sinh vien sau khi chen truoc Max la :")
        ds.in_()
        ds.xoa_MAX()
        print("Danh sach sinh vien sau khi xoa Max la :")
        ds.in_()
        ds.sap_chon()

if __name__ == "__main__":
    DanhSach.main()