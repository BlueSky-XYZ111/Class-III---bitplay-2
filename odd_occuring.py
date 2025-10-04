def odd_occuring(arr):
    result = 0
    for num in arr:
        result ^= num 
    return result

arr = []
arr_size = int(input("Enter the size of the array: "))

while(arr_size != 0):
    number = int(input("Enter the number: "))
    arr.append(number)
    arr_size -= 1

print(odd_occuring(arr))