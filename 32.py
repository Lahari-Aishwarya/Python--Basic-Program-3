






try:
    a=int(input("enter a value:"))

    print(10/a)
except (ZeroDivisionError,ValueError):
    print("do not enter 0 and only enter numbers") 

else:
    print("no error")