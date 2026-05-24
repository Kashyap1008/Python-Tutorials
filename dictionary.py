student = {'name':'john','age':25,'gender':'M','courses':['maths','physics']}
print(student)
print(student['age'])


print(student.get("name"))
print(student.get("phone"))

print(student.get("phone","not found"))
student['phone']='555-555-555'

print(student.get("phone"))


student.update({'name':'cee cee','age':5})
print(student)

del student['phone']
print(student)

print(student.keys())
print(student.values())
print(student.items())


for key,values in student.items():
    print(key,values)