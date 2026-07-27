#with statement:

with open("third.txt","r")as file:
    data=file.readlines()
    
    for i in data:
        print(i.upper())

