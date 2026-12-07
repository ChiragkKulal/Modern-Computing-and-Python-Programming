positive_sum = 0
negative_sum = 0

print("Enter integers one by one (enter 0 to stop):")

while True:
    num = int(input("Enter a number: "))
    
    if num == 0:
        break
    elif num > 0:
        positive_sum += num
    else:
        negative_sum += num

print("\nSum of positive numbers:", positive_sum)
print("Sum of negative numbers:", negative_sum)
