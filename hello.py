message = 'hello guys'
msg = "kashyap's code"
mssg = 'kashayp\'s code'
msssg = '''this is my code and
you are not allowed to touch this'''

print(message)
print(msg)
print(mssg)
print(msssg)
print(len(message))
print(message[0])
print(message[0:5])
print(message[4::-1])
print(message.count('h'))
print(message.count('l'))
print(message.find('o'))
print(message.find('ironman'))
message = message.replace("guys","gals")
print(message)

a= 'to'
b='kaise ho app log'
a= a +'... ' + b + 'majeme ho na'
print(a)
a='to'
a="{}... {} majeme ho na".format(a,b)
print(a)

a='to'
a=f"{a}... {b.upper()} majeme ho na"
print(a)
print(help(a.lower))