with open("sample.txt","r")as file:
    data=file.read()
    print(data)
    print(len(data))
    print(len(data.split()))
    print(len(data.splitlines()))
