




#with statement:
a=[]
with open("third.txt","r")as file:
    data=file.readlines()
    
    for i in data:
        a.append(i.upper())
print(a)        

