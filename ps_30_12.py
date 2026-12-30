# Given a string, write a program to count and print the total number of vowels (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels.



l = "count"
count = 0

for i in l:
    if i in "aeiou":
        count = count + 1

print(count)

# Given a number, check if it's a prime number or not. 
num = int(input("enter the number: "))
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count = count + 1

if count == 2:
    print("its prime")
else:
    print("not prime")

# Given an array of integers, count the number of occurrences of the maximum number

num=[9,45,67,88,90]
max_val=num[0]
count=0
for i in range(1,len(num),+1):
    if max_val<num[i]:
        count=count+1
        max_val=num[i]
print(count)