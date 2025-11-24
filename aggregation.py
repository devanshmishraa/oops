class Customer:
    def __init__(self,name,gender,address):
        self.name = name
        self.gender = gender
        self.address = address

    def edit_profile(self, new_city, new_state,new_pin, new_name=None):
            self.name = new_name
            self.address.change_address(new_city,new_state,new_pin)




class Address:
    def __init__(self,city,state,pin):
        self.city = city
        self.state = state
        self.pin = pin
    
    def change_address(self, new_city, new_state, new_pin):
        self.city = new_city
        self.state = new_state
        self.pin = new_pin


add = Address("indore","MP",452001)
cust = Customer("ram","male",add)


cust.edit_profile("Bangalore", "Karnataka",560016)
print(cust.name)
print(cust.address.city)


