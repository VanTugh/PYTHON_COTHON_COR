import string
import random

LETTERS = string.ascii_letters
NUMBER =string.digits
PUNCTUATION =string.punctuation

def get_length_pass():
    get_pass=input("how long do you want your password : ")
    return int(get_pass)

def generate_PASS(length):
    
    pintable = f'{LETTERS}{NUMBER}{PUNCTUATION}'
    # chuyen thanh list
    pintable=list(pintable)

    # sap
    random.shuffle(pintable)

    new_pass= random.choices(pintable,k=length)
    new_pass =" ".join(new_pass)
    return new_pass

def main():
    length=get_length_pass()
    passwo=generate_PASS(length)
    print(passwo)

if __name__ == "__main__":
    main() 





















# def length_pass():
#     length=input("how long do you want your password : ")
#     return int(length)
# def generate_Password(length=8) :
#     printtable=f'{LETTERS}{NUMBER}{PUNCTUATION}'

#     # chuyen thanh list de random
#     printtable= list(printtable)
#     #sap
#     random.shuffle(printtable)

#     new_pass= random.choices(printtable,k=length)
#     new_pass= " ".join(new_pass)
#     return new_pass
# def main():
#     leng_pass=length_pass()
#     passwo = generate_Password(leng_pass)
#     print(passwo)

# if __name__ == "__main__":
#     main()