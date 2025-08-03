class person:
    def __init__(self,name= " ", dob = " ", address = " ", gender = "Male"):
        self.name = name
        self.dob = dob
        self.address= address
        self.gender=gender
    def nhap(self):
        self.name=input("nhap ho ten : ")
        self.dob = input("Nhập ngày tháng năm sinh: ")
        self.address = input("Nhập địa chỉ: ")
        gender_input = input("Nhập vào giới tính (1 = Male, 0 = Female): ")
        self.gender = "Male" if gender_input.strip()=="1" else "Female"
    
    def inTD(self):
        print(f"{'Name':<20} {'Date of birth':<20} {'Address':<20} {'Gender':<20}")
    
    def inTT(self):
        print(f"{self.name:<20} {self.dob:<20} {self.address:<20} {self.gender:<20}")