def factorial(number):
    result = 1
    for value in range(1,number + 1):
        result*=value
    return result
number=int(input("enter  a positive integer:"))
if number>0:
    print(f"factorial of {number} is {factorial(number)} ")
else:
    print("please enter a positive integer:")