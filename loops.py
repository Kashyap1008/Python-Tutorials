nums = [1,2,3,4,5,6,7,8,9]

for num in nums :
    if (num==5):
        print('found 5')
        break
    print(num)


print()


for num in nums :
    if (num==5):
        print('found 5')
        continue
    print(num)


for num in nums:
    for letter in 'abc':
        print(num,letter)


for i in range(10):
    print(i)

for i in range (1,11):
    print(i)

x=0

while x < 10 :
    print(x)
    x+=1
x=0
while True:
    print(x)
    if x==5 :
        break
    x+=1
