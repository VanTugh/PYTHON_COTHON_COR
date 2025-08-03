from person import person
class employee(person):
    def __init__(self, name=" ", dob=" ", address=" ", gender="Male", date_hired=""):
        super().__init__(name, dob, address, gender)
        self.date_hired= date_hired
    def nhap(self):
        print(" hay nhap thong tin nhan vien ")
        super().nhap()
        self.date_hired = input(" nhap vao so ngay thue :")
    def inTD(self):
        print("Thông tin nhân viên:")
        print(f"{'Name':<20} {'Date of birth':<20} {'Address':<20} {'Gender':<20} {'Date Hired':<20}")
    def inTT(self):
        print(f"{self.name:<20} {self.dob:<20} {self.address:<20} {self.gender:<20} {self.date_hired:<20}")