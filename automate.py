import os

os.chdir('\\movies')

print(os.getcwd())


for f in os.listdir():
    
    if(f[4]=='b'):
        new_name='{}.mkv'.format(f)
        os.rename(f,new_name)
    
    