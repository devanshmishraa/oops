import requests

class IRCTC:
    def __init__(self):
        user_input = input("""How would you like to proceed?
        1.Enter 1 to check live train status
        2.Enter 2 to check PNR
        3.ENter 3 to check train schedule""")

        if user_input == "1":
            print("live train")
        if user_input == "2":
            print(" pnr")

        else:
            self.train_schedule()

    def train_schedule(self):
        train_no = input("Enter the train no.")
        self.fetch_data(train_no)
    
    def fetch_data(self, train_no):
        data = requests.get("http://indianrailapi.com/api/v2/TrainSchedule/apikey/30c382602bfa67c8a7c580e6cfe2becb/TrainNumber/{}".format(train_no))

        data = data.json()

obj = IRCTC()