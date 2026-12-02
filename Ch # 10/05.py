
class Train:

    NumberOfSeats=20

    def Book_Ticket(self,name):
        print(f"{name}! Your Ticket has Booked")
        self.NumberOfSeats-=1
    
    def Get_Status(self):
        print(f"{self.NumberOfSeats} are available to book.")
    
    def Get_Fair():
        print("Fare is 500_Rs")
    
t=Train()
t.Book_Ticket("Afzaal")
t.Get_Status()