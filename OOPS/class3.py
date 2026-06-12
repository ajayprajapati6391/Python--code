class Student():
    def set_value(self,sid,sname,scourse):
        self.sid=sid
        self.sname=sname
        self.scourse=scourse
    def print_value(self):
        print("Student id :",self.sid)    
        print("Student name :",self.sname)
        print("Student course :",self.scourse)

obj1=Student()
obj2=Student()
obj1.set_value(101,"Ajay","BCA")
obj1.print_value()

obj2.set_value(101,"Rakesh","MCA")
obj2.print_value()