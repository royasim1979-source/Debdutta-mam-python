class transport:
    def __init__(self,x):
        self.Type = x
    def show(self):
        print("The type of transport is =",self.Type)
class bus(transport):
    def input_val(self,x,y,z):
        self.seat_number = x
        self.source = y
        self.destination = z
    def show_all(self):
        print("The seat number, source and destination is =",self.seat_number,self.source,self.destination)
Type = input("Enter the type of transport:")
obj1 = transport(Type)
seat_number = int(input("Enter the seat number:"))
source = input("Enter the source:")
destination = input("Enter the destination:")
obj2 = bus()
obj2.input_val(seat_number,source,destination)
obj2.show()
obj2.show_all()
