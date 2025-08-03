with open("practice.txt",'r') as f:
    data = f.read()
f=open("practice.txt",'w')
f.write(data.replace("java","python"))
print(data)
print(data.find("learning"))