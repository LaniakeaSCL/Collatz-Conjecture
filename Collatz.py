number = int(input(""))
while number != 1:
    print(number)
    if (number % 2) == 1:
        number = number * 3 + 1
    else:
        number //= 2
print(number)