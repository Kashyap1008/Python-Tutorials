courses = ['history', 'math', 'physics','chemistry']

print(courses)
print(len(courses))
print(courses[3])
print(courses[-2])
print(courses[0:2])

courses.append('arts')
print(courses)

courses.insert(0,'java')
print(courses)

courses.extend(['dbms','oop'])
print(courses)

courses.remove('physics')
print(courses)

courses.pop()
print(courses)

popped =courses.pop()
print(popped)
print(courses)

courses.reverse()
print(courses)

courses.sort()
print(courses)

a=[1,5,9,2,3,7,4]
a.sort()
print(a)

a.sort(reverse=True)
print(a)

courses = ['history', 'math', 'physics','chemistry']
sorted_courses=sorted(courses)#returns the sorted one
print(sorted_courses)

#a list of nums
print(min(a))
print(max(a))
print(sum(a))

print(courses.index('chemistry'))
print('dbms' in courses)

for index,course in enumerate(courses,start=1):
    print (index,' ',course)

courses_str = ', '.join(courses)
print(courses_str)

new = courses_str.split(', ')
print(new)

list_1=courses
print(courses)
print(list_1)
list_1[0]='arts'
print(courses)
print(list_1)


tuple1=('hs','mats','sci','com')
tuple2=tuple1
#tuple2[0]='dbms'   not alllowed
print (tuple1)
print(tuple2)

set1={'hp','vk'}
set2={'ms','rs','vk'}
print(set1.intersection(set2))
print(set1.difference(set2))