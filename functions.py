def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# Read an integer from the user
number = int(input("Enter an integer: "))

# Call the function and print the result
result = check_number(number)
print(f"The number {number} is {result}.")
