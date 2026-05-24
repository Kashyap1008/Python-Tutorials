class employee:

    
    
    def __init__(self,fname='',lname='',salary=0):
        self.fname = fname
        self.lname = lname
        self.salary =salary
        
    @property
    def email(self):
        return ('{}.{}@email.com'.format(self.fname,self.lname))
    @property
    def fullname(self):
        return self.fname + ' ' + self.lname
    
    @fullname.setter
    def fullname(self,name):
        fname,lname =name.split(' ')
        self.fname =fname
        self.lname =lname
    
    @fullname.deleter
    def fullname(self):
        print('deleting name .....')
        self.fname =None
        self.lname =None


emp1 = employee('corey','scrafer',62000)
emp2 = employee('tulsko','java',90000)


print(emp1.fname)
print(emp1.email)
print(emp1.fullname)


emp1.fullname='hardik pandya'

print(emp1.fname)
print(emp1.email)
print(emp1.fullname)

del emp1.fullname



