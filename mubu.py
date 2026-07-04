# s = input("Enter a string: ")

# upper = 0
# lower = 0

# for ch in s:
#     if ch.isupper():
#         upper += 1
#     elif ch.islower():
#         lower += 1

# print("Uppercase letters:", upper)
# print("Lowercase letters:", lower)


# largst and smallwst number

# numbers = [12, 45, 7, 89, 23]

# largest = numbers[0]
# smallest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num
#     if num < smallest:
#         smallest = num

# print("Largest:", largest)
# print("Smallest:", smallest)



# s = "programming"
# count = 0

# for ch in s:
#     if ch in "aeiouAEIOU":
#         count += 1

# print("Number of vowels:", count)

# num=[10,20,30,40,50]
# for i in range(len(num)-1,-1,-1):
#     print(num[i])


# num = int(input("Enter a number: "))

# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num //= 10

# if original == reverse:
#     print("Palindrome")
# else:
#     print("Not Palindrome")  


# num = float(input("Enter a number: "))

# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")    

# amstrong or not

# num = int(input("Enter a number: "))

# original = num
# power = len(str(num))
# total = 0

# while num > 0:
#     digit = num % 10
#     total += digit ** power
#     num = num // 10

# if total == original:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")

# sum of even and odd number

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# even_sum = 0
# odd_sum = 0

# for num in numbers:
#     if num % 2 == 0:
#         even_sum += num
#     else:
#         odd_sum += num

# print("List:", numbers)
# print("Sum of Even Numbers:", even_sum)
# print("Sum of Odd Numbers:", odd_sum)

# element between two list

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = []

for item in list1:
    if item in list2:
        common.append(item)

print("Common elements:", common)