class Employee:
    def __init__(self,eid,ename,ecomp):
        self.eid=eid
        self.ename=ename
        self.ecomp=ecomp
    def print_record(self):
      print("Employee id :",self.eid)
      print("Employee name :",self.ename)
      print("Employee company :",self.ecomp)

emp=Employee(1001,"Jack","Microsoft")
emp.print_record()    