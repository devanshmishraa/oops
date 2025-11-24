class Bank:
    __counter = 1
    __ifsc = "98ds089s"

    def __init__(self):
        self.__pin = ""
        self.__balance = 0

        self.sno = Bank.counter
        Bank.__counter =Bank.__counter+1

        self.ifsc = Bank.ifsc

    # Now if we want to make static fuction private and use the getter and setter for it 
    # Static methods do not require self
    @staticmethod
    def get_counter():
        return Bank.__counter

    @staticmethod
    def set_counter(new):
        if type(new) == int:
            Bank.__counter = new
        else:
            print("Not Allowed")

print(Bank.get_counter())

Bank.set_counter(5)

print(Bank.get_counter())


# c1 = Bank()
# c2 = Bank()

# print(c1.ifsc)
# print(c2.ifsc)

# print(c1.sno)
# print(c2.sno)

# print(c1.counter)
# print(Bank.counter)

