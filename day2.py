# 1.	🧙‍♂️ The Magic Number
# A wizard has a magical number. To unlock a treasure chest, he repeatedly adds all the digits of the number until only a single digit remains.
# For example:
# 9875 → 9+8+7+5 = 29 → 2+9 = 11 → 1+1 = 2
# The final single digit is called the Magic Digit.
# Task: Given a number N, find its Magic Digit.
# Input:
# 9875
# Output:
# 2

# a= int(input("enter a number:"))
# digit_sum =0
# while a>0:
#     last_digit = a % 10
#     digit_sum=digit_sum+last_digit
#     a=a//10
# print (digit_sum)    



# 🚗 Lucky Car Number
# Ravi wants to buy a car. He believes that a car number is lucky if its digital root is 7.
# Given the car registration number N, determine whether it is lucky.
# Input:
# 2356
# Calculation:
# 2 + 3 + 5 + 6 = 16
# 1 + 6 = 7
# Output:
# Lucky Car


# n = int(input("enter a number:"))
# digit_sum=0 if n==0 else 1+(n-1)%9
# if digit_sum==7:
#     print("lucky car")
# else :
#     print("not a lucky car")  

# 3. 🏆 Tournament Player ID
# In a gaming tournament, every player receives a unique numeric ID.
# The organizer calculates the digital root of the ID and uses it as the player's ranking code.
# Given N, calculate the ranking code.
# Input:
# 99999
# Output:
# 9

# n = int(input("enter a number"))
# while n >= 10:
#     total = 0
#     while n > 0:
#         total += n % 10
#         n //= 10
#     n = total
# print(n)

# 4. 🔐 Secret Door Code
# A secret door accepts a number only if its digital root is even.
# Given a secret number N, determine whether the door should open.
# Input:
# 45678
# Calculation:
# 4+5+6+7+8 = 30
# 3+0 = 3
# Since 3 is odd:
# Output:
# Door Locked

# n=int(input("enter a number:"))
# while n >=0:
#     total = 0
#     while n>0:
#         total += n% 10
#         n//10
#     n = total    
# if n % 2 == 0:
#     print("Door locked")
# else:
#     print("Door not locked")    

# 5. 💰 Treasure Hunter
# A treasure hunter finds several treasure boxes. Each box contains a number representing the amount of gold inside.
# The treasure is considered special if its digital root is 9.
# Given the amount of gold N, determine whether the treasure is special.
# Input:
# 999
# Output:
# Special Treasure

# n = int(input("Enter a number:"))
# while n>0:
#     total=0
#     while n>0:
#         total += n% 10
#         n//10
#     n=total
# if n==9:
#     print("Special treasure")
# else:
#     print("Not a special treasure")           

# 6. 🐉 Dragon Energy
# A dragon has an energy value N. Every time the dragon attacks, its energy is reduced to its digital root.
# The dragon can continue attacking only while its energy is greater than 1.
# Given the initial energy N, determine the final energy after the reduction process.
# Input:
# 123456789
# Output:
# 9

# n = int(input("enter a number:"))
# while n > 9:
#     total = 0
#     while n > 0:
#         total += n % 10
#         n //= 10
#     n = total
# print(n)

# 7. 🎟️ Lucky Ticket — Good Interview Problem
# A lottery company considers a ticket lucky if its digital root is equal to the given lucky number K.
# Given N and K, determine whether the ticket is lucky.
# Input:
# N = 12345
# K = 6
# Calculation:
# 1+2+3+4+5 = 15
# 1+5 = 6
# Output:
# Lucky Ticket

n = int(input("enter nth number:"))
k = int(input("enter kth number:"))

digital_root = 0 if n == 0 else 1 + (n - 1) % 9

if digital_root == k:
    print("Lucky Ticket")
else:
    print("Not Lucky")