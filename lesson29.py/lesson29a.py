def divide(a, b):
    count = -1
    while a >= 0:
        a = a - b
        count+=1
    return count


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(divide(a, b))

