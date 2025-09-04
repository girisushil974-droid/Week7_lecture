""""
Acitvitym to practice Pokemon OOp
"""
# class Pokemon():
#     def __init__(self, name, type, weak_to_type, attack_name, Level):
#         self. name= name
#         self. type= type
#         self. weak_to_type=weak_to_type
#         self.attack_name=attack_name
#         self.Level=Level
#         # attack
#     def attack(self):
#         print(f"{self.name} used {self. attack_name}. It was a hit")

#             #Level up
#     def levelup( self, number):
#         new_level=self.Level +number
#         print(f"{self.name} has leveled up to {new_level}")
# pokemon1=Pokemon("Froakie","water","grass", "water blasgt", 5)
# pokemon1.attack()
# pokemon1.levelup(1)
class Bank():
    def __init__(self, account_number, account_holder_name, balance):
        self.account_number=account_number
        self.account_holder_name=account_holder_name
        self.balance=balance
        #method deposit
    def deposit(self,amount):
        
        self.balance = self.balance + amount
        print(f"your amount is{self.balance} ")

    def withdraw(self, amount):
        if self.balance>amount:
    
            self.balance = self.balance - amount
            print(f"your money after withdraw {amount}")
        else:
            print("Aukat bhul gaya madarchod.")

    def check_balance(self):
        print(f"new balance {self.balance}")



bankmoney=Bank(4455, "paappu", 5000)  
bankmoney.deposit(3)
bankmoney.withdraw(60000)
bankmoney.check_balance()



            
        
