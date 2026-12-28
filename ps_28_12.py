# Find GCD between 3 numbers (5 marks)
a=int(input("enter number1:"))
b=int(input("enter number2:"))
c=int(input("enter number3:"))
gcd=min(a,b,c)
for i in range(1,gcd+1):
    if a%i==0 and b%i==0 and c%i==0:
        print(i)

# Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element (5 marks).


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

# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR

# Explanation
# Sample Input
# The first line indicates the number of lines of the input
# The next time indicates the items and space with price
# M is Mug, J is Jeans, T is for T shirt, P is for Pen
# Sample Output
# 3 Mugs is 1500
# 1 Jeans is 3000
# 2 Tshirt is 3000



n = int(input())

total = 0

for i in range(n):
    item, quantity = input().split()
    quantity = int(quantity)

    if item == "M":
        price = 500
    elif item == "J":
        price = 3000
    elif item == "T":
        price = 1500
    elif item == "P":
        price = 10

    amount = price * quantity
    total = total + amount

print(total, "total")













