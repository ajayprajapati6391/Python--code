class Sample():
    def set_value(self,a):
        self.a=a
    def print_value(self):
        print("value of a",self.a)

obj1=Sample()
obj2=Sample()
obj1.set_value(10)
obj2.set_value(20)
obj1.print_value()
obj2.print_value()            