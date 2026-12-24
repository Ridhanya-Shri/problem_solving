#Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element. (10 Marks)

arr=[23,44,66,77,88,99]
tar=int(input("enter the number:"))
comparisons=0
left=0
right=len(arr)-1
result=-1
if arr==[]:
    print("element not found")
while left>right:
    mid=(left+right)//2
    comparisons=+1
    if arr[mid]==tar:
        result=mid
        break
    elif arr[mid]>tar:
        left=mid+1
    elif arr[mid]<tar:
        right=mid-1
print("comparisons",comparisons)
print("target",result)
    
# Given an array of years, print all the years that are leap years. (5M) 
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).
# Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, is a leap year (for example, 2004 or 2024). [1, 2, 3]
# Quick Examples
# 2000: Leap year (divisible by 400)
# 2004: Leap year (divisible by 4, not by 100)
# 1900: Not a leap year (divisible by 100, but not by 400)
# 2023: Not a leap year (not divisible by 4)

yr=[2000,2004,1900,2023]
for i in range(0,len(yr)):
    if yr[i]%400==0 and yr[i]%4==0 and yr[i]%100!=0:
        print(i)



# Given an array of strings, find the string that comes first alphabetically without using any library functions


arr = ["banana", "apple", "orange", "grapes"]

smallest = arr[0]

for i in range(1, len(arr)):
    if arr[i] < smallest:
        smallest = arr[i]

print("First alphabetical string:", smallest)






