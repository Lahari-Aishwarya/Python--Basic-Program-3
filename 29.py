






try:
    a=int(input("enter a value:"))

    print(10/a)
except ZeroDivisionError:
    print("it is an error") 
except ValueError:
    print("enter numbers only:")       

else:
    print("no error")