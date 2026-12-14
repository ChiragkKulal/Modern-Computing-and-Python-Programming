def factorial (n):
    if n<0:
        return None
    result=1
    for i in range (2,n+1):
        result*=i
    return result
def simple_interest (principle,time,rate=5.0):
    return(principle*time*rate)/100
square=lambda x:x*x
n=int(input("enter a number for factorial:"))
fact=factorial(n) 
if fact is None:
    print("factorial is ND for negative numbers")
else:
    print("factorial=",fact)
p=float(input("enter principle amount:"))
t=float(input("enter time in years:"))
print("simple interest(default rate 5%)=",simple_interest (p,t))
x=float(input("enter a number to find its square:"))
print("square=",square(x))



import mymath
a=float(input("enter first number:"))
b=float(input("enter second number:"))
print("additin +",mymath.add (a,b))
print("substraction=",mymath.subtract (a,b))
print("multiplication=", mymath.multiply (a,b))
print("division =",mymath.divide(a,b))