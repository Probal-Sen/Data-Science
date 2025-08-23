import matplotlib.pyplot as plt
x=[]
y=[]
def custom():
    plt.title(input("Give Title of this Image: "))
    plt.xlabel(input("Enter X label Name: "))
    plt.ylabel(input("Enter Y label Name: "))
    plt.show()
def linegraph():
    input_data()
    plt.plot(x,y)
    custom()
    return
def Bar():
    input_data()
    plt.bar(x,y,color="orange",label='bar chart')
    custom()
    return
def Pie():
    value= []
    region=[]
    n =int(input("Enter no. of Data: "))
    for i in range(n):
        value.append(int(input("Enter value: ")))
    for i in range(n):
        region.append(input("Enter Region: "))
    plt.pie(value,labels=region,autopct='%1.1f%%')
    plt.title(input("Enter Title Name: "))
    plt.show()
    return
def Histogram():
    scores=[]
    n =int(input("Enter no. of Data: "))
    for i in range(n):
        scores.append(int(input("Enter Value: ")))
    plt.hist(scores,color='orange',edgecolor='black',bins=5)
    custom()
    return
def input_data():
    n=int(input("Enter no. of Data: "))
    for i in range(n):
        x.append(input("Enter x value: "))
        y.append(int(input("Enter y value: ")))
    return
operation={
    '1':linegraph,
    '2':Bar,
    '3':Pie,
    '4':Histogram,
    '5':exit
}

while True:
    print('--------------')
    print('Menu\n1)Line Graph\n2)Bar Graph\n3)Pie Chart\n4)Histogram\n5)Exit')
    print('--------------')
    choice= input("Enter Which type of Graph You want?: ")
    if choice in ['1','2','3','4']:
        if choice=='1':
            linegraph()
        elif choice=='2':
            Bar()
        elif choice=='3':
            Pie()
        elif choice=='4':
            Histogram()
    elif choice=='5':
        print("Successfully Exited!")
        break
    else:
        print('Enter Valid Option!')

    print("Garph Generation Succesful ✅")
