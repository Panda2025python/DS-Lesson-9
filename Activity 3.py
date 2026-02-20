def printtwoodd(arr, size):
    xorof2 = arr[0]
    x = 0
    y = 0
    Set_bit = 0
    for i in range(1, size):
        xorof2 = xorof2 ^ arr[i]
    Set_bit = xorof2 & ~(xorof2 - 1)
    for i in range(size):
        if(arr[i] & Set_bit):
            x = x ^ arr[i]
        else:
            y = y ^ arr[i]
    print("The 2 odd elements are", x, "and", y)
arr = []
arr_size = int(input("Enter size of the array:"))
for i in range(0, arr_size):
    z = int(input("Enter element:"))
    arr.append(z)
printtwoodd(arr, arr_size)