# Take input size
n = int(input("How many elements you want in your list = "))

numbers = []

# Input elements
for i in range(0, n):
    val = int(input(f"Enter element number [{i}] : "))
    numbers.append(val)

# Print even numbers
for i in range(0, n):
    if numbers[i] % 2 == 0:
        print(numbers[i], end=" ")

#END