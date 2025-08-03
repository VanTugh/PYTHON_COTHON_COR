# new_list  [<action> for <item> in <iterator> if <some condition>]
#example
even_num = [i for i in range(0,10) if i%2 == 0]
print(even_num)

# example 
transactions =[100,200,300,400,500]
tax=0.08
service_charge =0.07
def get_tax_of_service(bill):
    return bill+bill*tax+bill*service_charge

def get_bill():
    bill=[get_tax_of_service(bill) for bill in transactions ]
    return bill
def main():
    bill=get_bill()
    print(bill)
if __name__ == "__main__":
    main()

# function of list
# zip() :looping though two list simultaneously
# example
Footballer = ['Ronanldo', 'Messi' ,'Mbappe']
CLB =['REAL MADRID','BARCA','PSG']
for index, (fot, clb) in enumerate(zip(Footballer, CLB)):
    print(f'{index+1} .{fot} is in {clb}')
#sorted()
check_list=[{'name':'Van Tung','age':'20','job':'DEV'},
                     {'name':'SOL7','age':'41','job':'APPER'},
                     {'name':'DRT','age':'23','job':'MASTER CHEF'}]
sort_by_name =sorted(check_list,key= lambda el:el['name'])
print(sort_by_name)

sort_by_age =sorted(check_list,key= lambda el:int(el['age']))
print(sort_by_age)

sort_by_job =sorted(check_list,key= lambda el:el['job'])
print(sort_by_job)