class User:
    def login(self):
        print("login")

    def register(self):
        print("Register")

class Student(User):
    def enroll(self):
        print("Enroll")
    
    def review(self):
        print("Review")

student1 = Student()

student1.enroll()
student1.review()
student1.register()
student1.login()

user1 = User()
# user1.review() as this the object of the parent class so it will not be able to inherit from child class