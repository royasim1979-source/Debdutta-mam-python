class student:
    def __init__(self,roll):
        self.roll_no = roll
    def insert(self,name,dept):
        self.student_name = name
        self.department = dept
    def show(self):
        print("The Name , Roll number and department is = ",self.student_name,self.roll_no,self.department)
roll = int(input("Enter the roll number :"))        
obj1 = student(roll)
Name = input("Enter the name of the student:")
Dept = input("Enter the department name:")
obj1.insert(Name,Dept)
obj1.show()
