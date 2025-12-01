#create student class that take name and marks of three subject as argument in constructor.
#Then create a method to print the average

class Student:
    def __init__(self,name,marks):#marks as list
        self.name=name
        self.marks=marks
    #method to claculate the avg of marks
    def avg(self):
        sum=0
        for  i in self.marks:
            sum=i+sum
        print("hi",self.name,"your avg score is",sum/3)


s1=Student("Rabin",[50,40,60])
print(s1.name)
print(s1.marks)
s1.avg()
