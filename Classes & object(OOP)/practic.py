"""

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def print_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("HI",self.name,"your average score is",sum/3)

        return self.name,self.marks
        

s1=Student("Sarosh",[76,87,98])
#s1.print_avg()
print(s1.print_avg())

"""


class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc

    def debit(self,amount):
        self.balance -=amount
        print("Rs.",amount,"was debited")
        print("total balance =",self.get_balance())

    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited")
        print("total balance =",self.get_balance())

    def get_balance(self):
        return self.balance


acc1=Account(10000,12345)
acc1.debit(1000)
acc1.credit(1500)
acc1.credit(10000)
print(acc1.balance)