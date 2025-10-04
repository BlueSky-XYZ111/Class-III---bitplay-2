def twoOdd(arr):
    xorof2 = arr[0]
    x = 0 
    y = 0 
    Setbit = 0 
    for i in range(1, len(arr)):
        xorof2 = xorof2 ^ arr[i]

    Setbit = xorof2 & ~(xorof2 - 1)

    for i in range(len(arr)):
        if(arr[i] & Setbit == 1):
            x = x ^ arr[i]
        else:
            y = y ^ arr[i]

    print(f"Two odd elements are {x} and {y} . ")


arr = []
arr_size = int(input("Enter the size of the array: "))
for i in range(0 , arr_size):
    z = int(input("Enter the element: "))
    arr.append(z)

twoOdd(arr)