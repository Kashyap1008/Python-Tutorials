import csv

html_output =""
names = []

with open('Pyhton\\pt.csv','r') as data_file:
    csv_data = csv.reader(data_file)
    next(csv_data)
    for line in csv_data :
        names.append(f"{line[0]} {line[1]}")





#for name in names :
 #   print (name)



