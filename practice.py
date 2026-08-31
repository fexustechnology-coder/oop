# class Developer:
#     platform = "FEXUS TECHNOLOGY"
#     country = "PAKISTAN"

#     def __init__(self, name, age, experience, field)->None:
#         self.name = name
#         self.age = age
#         self.experince = experience
#         self.field = field

#     def Speak(self):
#         print("I am Speaking!")

#     def Walk(self):
#         print("I am Walking!")

#     def Watching(self):
#         print("I am Watching!")


# d1 = Developer("Usman", 18, 3, "Artificial Intelligence")
# d1.Speak()
# d1.Walk()
# d1.Watching()



class Bank:
    bank_name = "Bank Al Habib"
    user_citizen = "Pakistan"

    def __init__(self, balance):
        self.balance = balance

    def Cash(self):
        print(self.balance)

    def Deposit(self, num):
        self.balance = self.balance + num
        print(f"{num} are successfully deposited in your Bank!")


    def Withdraw(self, num):
        if num <= self.balance:
            self.balance = self.balance - num
            print(f"{num} are successfully withdrawal from your Bank")        
        else:
            print(f"In sufficient Balance")


    def Pass(self):
        password = input("Enter password")
        if password == 123456:
            print("You are successfully able to deposit or withdraw the Cash")
        else:
            print("Transaction Failed! Enter your password Again")

    def Run(self, num):
        user = input("Wants to deposit or withdraw?")
        
        if user == self.Withdraw:
            b1.Withdraw()
        else:
            b1.Deposit()



b1 = Bank(0)

b1.Pass()
b1.Run()















