#simple program
for i in range (1,6):
    print(i)


#5!=5*4*3*2*1=120
n=int(input("enter a number :"))
fact=1
for i in range (1,n+1):
    fact=fact*i
print("factorial of",n,"is",fact)


n=int(input("enter a number:"))
for i in range (1,11):
    print("*",i,"=",n*i)


#simple program
for i in range (1,4):
    for j in range (1,6):
        print("*",end="")
    print()



for i in range (1,6):
    for j in range(1,i+1):
        print("j",end="")
    print()