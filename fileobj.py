


with open('test.txt','r') as f:
    #f_contents = f.read()
    #print(f_contents)

    ##f_contents=f.readlines()
    #f_contents=f.readline()

    #print(f_contents,end='')
    #f_contents=f.readline()

    #print(f_contents,end='')


    #for line in f:
    #    print(line,end=' ')
    f_contents=f.read(50)
    print(f_contents,end=" ")
    f_contents=f.read(100)
    print(f_contents,end=' ')

print(" ")
print()
with open('test.txt','r') as p:
    size=30
    p_contents =p.read(size)
    while len(p_contents) > 0 :
        print(p_contents)
        print(p.tell())
        p_contents =p.read(size)
    p.seek(0)
    p_contents=p.read(size)
    print(p_contents)

with open('test2.txt','w') as f:
    f.write('test')
    f.seek(0)
    f.write('op')
    




#print(f.read())   value error
print(f.closed)