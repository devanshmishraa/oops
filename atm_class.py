class Atm:
	#Constructor
	# special/magic/dunder methods
	def __init__(self):
		self.__pin = ""
		self.__balance = 0
		
		print(id(self))
		self.menu() #this fucntion will be automaticaty called bcz it is inside the __init__ or constructor

	def get_pin(self):
		return self.__pin
	
	def set_pin(self,new_pin):
		if type(new_pin)==str:
			self.__pin = new_pin
			print("Pin changed")
		else:
			print("Not allowed")

	# as normally methods and data both are accessible so someone else can modify our data by mistake
	def menu(self):
		user_input = input("""
		Hello how would you like to proceed?
		1.Enter 1 to create pin
		2.Enter 2 to deposit
		3.Enter 3 to withdraw
		4.Enter 4 to check balance
		5.Enter 5 to exit
		""")

		if user_input=="1":
			self.create_pin()
		if user_input=="2":
			self.deposit()
		if user_input=="3":
			self.withdraw()
		if user_input=="4":
			self.check_balance()



	def create_pin(self):
		self.__pin = input("Enter your pin")
		print("Pin set successfully")
	
	def deposit(self):
		temp = input("Enter your pin")
		if temp == self.__pin:
			amount = int(input("Enter the amount"))
			self.__balance = self.__balance + amount
		else:
			print("Incorrect pin")

	def withdraw(self):
		temp = input("Enter your pin")
		if temp == self.__pin:
			amount = int(input("Enter the amount"))
			if amount<self.__balance:
				self.__balance = self.__balance - amount
				print("Operation successfull")
			else:
				print("Insufficient fund")
		else:
			print("Invalid pin")
	
	def check_balance(self):
		temp = input("Enter your pin")
		if temp == self.__pin:
			print(self.__balance)
		else:
			print("Invalid pin")
		
