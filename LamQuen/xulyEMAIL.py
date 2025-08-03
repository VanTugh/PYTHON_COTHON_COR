
def processEmail(email):
    name_user= email[0:email.index("@")]
    print(name_user)
    name_main = email[email.index("@")+1:]
    print(name_main)
def main():
    email = input(" nhap vao email cua ban : ").strip()
    processEmail(email)

if __name__ ==  "__main__":
    main()