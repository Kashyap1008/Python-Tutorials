class employee:

    raise_amount =1.04
    
    def __init__(self,fname='',lname='',salary=0):
        self.fname = fname
        self.lname = lname
        self.salary =salary
        self.email = fname + '.' + lname + '@gmail.com'

    def fullname(self):
        return self.fname + ' ' + self.lname
    
    def apply_raise(self):
        self.salary = self.salary * self.raise_amount

    @classmethod
    def set_raise_amount(cls,amount):
        cls.raise_amount =amount

    @classmethod
    def form_string(cls,estr):
        fname ,lname , salary = estr.split('-')
        return cls(fname,lname,salary)
    
    def __repr__ (self):
        return "employee('{}','{}','{}')".format(self.fname,self.lname,self.salary)
    

    def __str__(self):
        return  '{} - {}'.format(self.fullname(),self.email)
    
    def __add__(self,other):
        return self.salary + other.salary
    

class developer(employee):
    raise_amount=1.10
    def __init__(self,prog_lang,fname='',lname='',salary=0,):
        super().__init__(fname,lname,salary)
        self.prog_lang = prog_lang

class manager(employee):
    def __init__(self,fname='',lname='',salary=0,employees=None):
        super().__init__(fname,lname,salary)
        
        if employees==None :
            self.employees = []
        else:
            self.employees = employees
    def add_employee(self,emp):
        if emp  not in self.employees :
            self.employees.append(emp)
    def remove_employee(self,emp):
        if emp  in self.employees :
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print('--->',emp.fullname())

    

dev1 =developer('java','rudra','trivedi',6000000)
dev2 =developer('python','rudra','patel',5300000)

print(dev1.email)

print(dev2.email)

print(dev2.salary)
dev2.apply_raise()
print(dev2.salary)

print(dev1.prog_lang)

mgr1= manager('steve','smith','6000000',[dev1])
print(mgr1.email)

mgr1.print_emps()

print(isinstance(mgr1,manager))
print(isinstance(mgr1,employee))
print(isinstance(mgr1,developer))

emp1= employee('kashayp','thummar',648418481)
emp2= employee('palak','laheri',500000000)

print(emp1)

print(emp1.__repr__())
print(emp1.__str__())

print(emp1 + emp2)


# __abc__    dunder method //special methods


