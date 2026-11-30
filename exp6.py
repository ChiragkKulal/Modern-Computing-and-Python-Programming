#addition of two number
def addition_of_two_number(x,y):
    sum=x+y
    sub=x-y
    prod=x*y
    div=x/y
    print(f"the sum of{x} and {y} is {sum}")
    print(f"the sub of{x} and {y} is {sub}")
    print(f"the prod of{x} and {y} is {prod}")
    print(f"the div of{x} and {y} is {div}")
x=int(input("enter first number:"))
y=int(input("enter second number:"))
addition_of_two_number(x,y)