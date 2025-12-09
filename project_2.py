import json
import random
import string
from pathlib import Path

class bank:
    database='data.json'   
    data =[]


    try:
        if Path(database).exists():
          with open(database) as f:
            data=json.loads(f.read())

    except Exception as err:
        print(f"error is {err}")    




    @classmethod
    def __update(cls):
        with open(cls.database,'w')as f:
            f.write(json.dumps(bank.data))

    @classmethod
    def __accountgenerate(cls):
         alpha=random.choices(string.ascii_letters,k=3)
         num=random.choices(string.digits,k=3)
         spchar=random.choices("!@#$%^&*()",k=2)
         id=alpha+num+spchar
         random.shuffle(id)
         return "".join(id)

         
    def create_account(self):
        info={
            "name":input("enter your name:"),
            "age":int(input("enter your age:")),
            "email":input("enter your email:"),
            "pin":input("set your pin:"),
            "accountNo":bank.__accountgenerate(),
             'balance' : 0

        }
        if info['age']<18 or len(str(info['pin'])) !=4:
            print("you are not eligable to create bank account")

        else:
            print("account created successfully")  
            for i in info:
                print(f"{i}:{info[i]}")
            print ("notedown your account number for future use")   

            bank.data.append(info)
            bank.__update()




    def deposite_amount(self):  
        accno=input("please tell your account number:")  
        pin=input("enter your pin:")
        userdata=[i for i in bank.data if i['accountNo']==accno and i['pin']==pin]
        if userdata == False:
            print("invalid")

        else:
            amount=int(input("enter a amount to deposite:")) 
            if amount <=0 or amount >100000:
                    print("not allowed")
            else:      
                    userdata[0]['balance']+=amount
                    bank.__update()
                    print(f"amount deposited ssuccessfully")


              




    def withdrawl_amount(self):
        accno=input("please tell your account number:")
        pin=input("enter your pin:")
        userdata=[i for i in bank.data if i['accountNo']==accno and i['pin']==pin]
        if userdata == False:
            print("invalid")
        else:
            amount=int(input("enter your amount to withdrawl:"))    
            if amount<=0 or amount>userdata[0]['balance']:
                print("not allowed")
            else:
                userdata[0]['balance']-=amount
                bank.__update()
                print("withdrawl successful")



    def check_balance(self):
        accno=input("please enter your account number:")
        pin=input("enter your pin:")
        userdata=[i for i in bank.data if i['accountNo']==accno and i['pin']==pin]
        if userdata == False:
            print("invalid")        
        else:
            print("your account details are:")
            for i in userdata[0]:
                print(f"{i}:{userdata[0][i]}")


    def delete_account(self):
        accno=input("please enter your account number:")
        pin=input("enter your pin:")
        userdata=[i for i in bank.data if i['accountNo']==accno and i['pin']==pin]
        if userdata == False:
            print("invalid")  

        else:
            index=bank.data.index(userdata[0])
            bank.data.pop(index)
            print("your account has been deleted successfully")
            bank.__update()


user=bank()

print("--------- BANK MANAGEMENT SYSTEM ---------")
print("1. create account")
print("2. deposit amount")
print("3. withdraw amount")
print("4. check balance")
print("5. delete account")
print("--------------------------------------------")

print("select your choice: 1/2/3/4/5")
choose=int(input())

if choose==1:
    user.create_account()

elif choose==2:
    user.deposite_amount()
    
elif choose==3:
    user.withdrawl_amount()     

elif choose==4:
    user.check_balance()

elif choose==5:
   user.delete_account()


