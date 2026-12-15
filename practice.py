#second largest number in an array
numbers = [10, 20, 4, 45, 99]
largest = 0
second_largest = 0
for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

# print(second_largest)

#remove duplicates and count frequency of each element in an array
numbers = [10, 20, 4, 45, 99, 10, 20]
frequency = {}
unique = {}
for i in numbers:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
        unique[i] = 1
       

# print(list(unique.keys()))
# print(frequency)


# # longest substring without duplicates
s = "banana"
n = len(s)
i = 0
m = "" 
while i < n:
    j = i
    ss = ""
    while j < n:
        if s[j] in ss:
            break
        ss += s[j]
        if len(ss) > len(m):
           m = ss
        j += 1
    i += 1

# print(m)
# print(len(m))



# # longest palindrome substring
s = "banana"
n = len(s)
i = 0
m = ""
while i < n:
    j = i
    ss = ""
    while j < n:
        ss += s[j]
        if ss == ss[::-1]:
           if len(ss) > len(m):
              m = ss
        j += 1
    i += 1

# print(m)
# print(len(m))

# find lcm
def lcm(a, b):
    i = max(a, b)

    while True:
        if i % a == 0 and i % b == 0:
            return i
        i += 1

a = 12
b = 18

# print("LCM =", lcm(a, b))
    
# find gcd
def gcd(a, b):
    i = min(a, b)

    while i > 0:
        if a % i == 0 and b % i == 0:
            return i
        i -= 1

# print("GCD =", gcd(12, 18))

# convert decimal to binary
def decimal_to_binary(n):
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    return binary

# print("Binary representation of 10:", decimal_to_binary(10))

# convert binary to decimal
def binary_to_decimal(binary):
    decimal = 0
    binary = str(binary)
    for i in range(len(binary)):
        decimal += int(binary[-(i + 1)]) * (2 ** i)
    return decimal

# print("Decimal representation of 1010:", binary_to_decimal(1010))

# K ROTATION WITHOUT SLICUNG
def rotate_array(arr, k):
    n = len(arr)
    k = k % n  
    for _ in range(k):
        last_element = arr[-1]
        for i in range(n - 1, 0, -1):
            arr[i] = arr[i - 1]
        arr[0] = last_element
    return arr
arr = [1, 2, 3, 4, 5]
k = 2
# print("Original array:", arr)
# print("Array after", k, "rotations:", rotate_array(arr, k))

# pasacl's triangle
def pascal_triangle(n):
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle
# print("Pascal's triangle for 5 rows:")
# for row in pascal_triangle(5):
#     print(row)

# hallowen pattern
def hollow_diamond(n):

    for i in range(n):
        for j in range(n-i-1):
            print(" ", end="")

        for j in range(2*i+1):
            if j == 0 or j == 2*i:
                print("*", end="")
            else:
                print(" ", end="")

        print()

    for i in range(n-2, -1, -1):
        for j in range(n-i-1):
            print(" ", end="")

        for j in range(2*i+1):
            if j == 0 or j == 2*i:
                print("*", end="")
            else:
                print(" ", end="")

        print()


# hollow_diamond(5)