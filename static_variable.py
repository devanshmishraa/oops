class Bank:
    counter = 1
    ifsc = "98ds089s"

    def __init__(self):
        self.__pin = ""
        self.__balance = 0

        self.sno = Bank.counter
        Bank.counter =Bank.counter+1

        self.ifsc = Bank.ifsc


c1 = Bank()
c2 = Bank()

print(c1.ifsc)
print(c2.ifsc)

print(c1.sno)
print(c2.sno)

print(c1.counter)
print(Bank.counter)