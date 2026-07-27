






try:
    a=int(input("enter a value:"))

    print(10/a)
except ZeroDivisionError:
    print("do not enter 0") 
except ValueError:
    print("enter numbers only")       

else:
    print("no error")