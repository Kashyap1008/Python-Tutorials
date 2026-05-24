

def hello_func():
    print('hello')
print(hello_func())

hello_func()

def hf(greeting,name='pipe'):
    return '{} {}function'.format(greeting,name)

print(hf('hello cooper'))

def student_info (*args,**kwargs):
    print(args)
    print(kwargs)

student_info('virat','kohli',name='ishan',surname='kishan')

p1=['virat', 'kohli']
p2={'name': 'ishan', 'surname': 'kishan'}

student_info(p1,p2)

student_info(*p1,**p2)
