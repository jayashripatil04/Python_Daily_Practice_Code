class Elements:

    def __init__(self):
        self.num = []

    def push(self,num):

        self.num.append(num)
        return self.num

    def pop(self):

        if not self.num:
            return "stack is empty"
        return self.num.pop()

    def peek(self):

        if not self.num:
            return "stack is empty"
        return self.num[-1]


my_list = Elements()
my_list.push(6)
my_list.push(4)
my_list.push(10)
print(my_list.push(7))
print(my_list.pop()," is removed from stack")
print("peeked element :",my_list.peek())


""" class BankAccount:

    def __init__(self,name, bal=0):

        self.name = name
        self.bal = bal

    def display(self):

        # self.set_details(self.name,self.bal)
        print(self.name,self.bal)

    def withdraw(self,amt):

        self.bal -= amt
        print(self.bal)

    def deposit(self,amt):

        self.bal += amt
        print(self.bal)

v1 = BankAccount('Mike',200)
v2 = BankAccount('Tom')

v1.display()
v2.display()

v1.withdraw(100)
v2.deposit(50)

v1.display()
v2.display() """
