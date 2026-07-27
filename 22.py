
#with statement:
a=[]
with open("third.txt","r")as file:
    data=file.readlines()
    
    for i in data:
        a.append(i.upper())
print(a)        

with open("fourth.txt","w")as file:
    for i in a:
        file.write(i[::-1]+"\n")
        #empty  list
        #with-->file-->third.txt-->read
        #readlines()-->
        #upper-->list stored
        #with--->fourth.txt--->w
        #reverse