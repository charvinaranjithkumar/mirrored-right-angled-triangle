height = int(input("Enter the height of the triangle: "))

for i in range(1, height + 1):
    # Print spaces first (height - i)
    print(' ' * (height - i), end='')
    # Then print stars (i)
    print('*' * i)
