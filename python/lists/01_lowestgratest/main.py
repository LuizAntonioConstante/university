print("Discover the biggerst and the smallest")

numbers = []

for i in range(5):
    error = True
    while error:
        entrace = input(f"Enter the {i+1} number: ")

        if entrace.isdigit():
            number = int(entrace)
            numbers.append(number)
            error =  False
        else:
            print("Select a correct number")

big = max(numbers)
bigindex = []

small = min(numbers)
smallindex = []

for index, i in enumerate(numbers):
    if i == big:
        bigindex.append(index+1)
    elif i == small:
        smallindex.append(index+1)


print(numbers)
print(f"{big} is the biggerst and it is in the '{bigindex}' position")

print(f"{small} is the smallest and it is in the '{smallindex}' position")
