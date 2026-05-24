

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

emp1= employee()
emp2= employee()


print(emp1)
print(emp2)


emp1.fname ='kashyap'
emp1.lname ='thummar'
emp1.email ='kashyap.thummar@gmail.com'
emp1.salary = 500000

emp2.fname ='megh'
emp2.lname ='kantariya'
emp2.email ='megh.kantariya@gmail.com'
emp2.salary = 800000

print(emp1.email)
print(emp2.email)


emp3 = employee('aaryasinh','dodiya',600000)

print(emp3.salary)
print(emp1.fullname())

print(employee.fullname(emp2))


print(emp3.salary)
employee.apply_raise(emp3)
print(emp3.salary)


print(emp1.raise_amount)

employee.set_raise_amount(1.05)

print(emp1.raise_amount)

emp2.set_raise_amount(1.06)

print(emp1.raise_amount)

# if we decrement at constructor we decrement at deconstructor

str3 = 'jon-Doe-500000'
str2 = 'maitra-amrutiya-520000'
str1 = 'aryan-mistry-560000'

emp4 = employee.form_string(str1)

print(emp4.fullname())


