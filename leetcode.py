# que no-1
# orderlist = [100, 20, 150, 200, 250, 300]
# total = 0
# for order in orderlist:
#     if order >= 100:
#         total = total + order
# print(total)

# que no-2
# orderlist = [100, 20, 150, 200, 250, 300, 80]
# biggest = orderlist[0]      

# for i in orderlist:
#     if i > biggest:         
#         biggest = i         

# print(biggest)

# que no-3
# orderlist = [105, 42, 17, 88, 31, 60, 204, 73]
# count = 0
# for i in orderlist:
#     if i % 2 == 0:
#         count += 1
#         print(i)
# print("Count of even numbers:", count)

# its been while since i have done this, but this i write the code without ai and main main part is last time i did on que 5 or 6 and now its on que3 well i did programming 


# que no-4
# orderlist = [105, 42, 17, 88, 31, 60, 204, 73]
# new_list = []
# for i in orderlist:
#     if i % 2 == 0:
#         new_list.append(i)
# print("Even numbers:", new_list)

# que no-5
# orderlist = [10, 20, 30, 40, 50]
# reverse_list = []
# for i in range(len(orderlist)-1, -1, -1):
#     reverse_list.append(orderlist[i])
# print("Reversed list:", reverse_list)

# que no-6
# orderlist = [10, 20, 30, 40, 50]
# for i in orderlist:
#     if i == 30:
#         print("found")

# ------------------------------------------------------------------------------------

# que no-7
# orderlist = [10, 20, 10, 30, 20, 40, 30, 50]
# new_orderlist = []
# for i in orderlist:
#     if i not in new_orderlist:
#         new_orderlist.append(i)
# print(new_orderlist)

# # Question 8: Count Frequency of Each Order (Dictionary)
# Given a list of orders, count how many times each order appears.
# Store the counts in a dictionary and print it.
# Expected output: {10: 2, 20: 3, 30: 1, 40: 2}

# orderlist = [10, 20, 10, 30, 20, 40, 20, 40]
# new_orderlist = {}

# for i in orderlist:
#     if i in new_orderlist:
#         new_orderlist[i] += 1
#     else:
#         new_orderlist[i] = 1

# print(new_orderlist)  

# Question 9: Count Each Letter in a Word (Dictionary)
# Given a word, count how many times each letter appears.
# Store the counts in a dictionary and print it.
# Expected output: {'b': 1, 'a': 3, 'n': 2}

# word = "banana"
# new_word = {}
# for i in word:
#     if i in new_word:
#         new_word[i] +=1 
#     else:
#         new_word[i] =1
    
# print(new_word)


# Question 10: Find the Most Frequent Letter (Dictionary + Max)
# Given a word, find which letter appears the most times and print it.
# Expected output: a

# word = "banana"
# new_word = {}

# for i in word:
#     if i in new_word:
#         new_word[i] += 1
#     else:
#         new_word[i] = 1

# number = max(new_word, key=new_word.get)
# print(number) 

# well this was a bit imp que i need to practice this que often
# iam wrinting this because i dont forgrt that i need to practice on this type que

# Question 11: Check for Duplicates (True or False)
# Given a list of numbers, print True if any number appears at least twice.
# Otherwise, print False.
# Expected output for [1, 2, 3, 1]: True
# Expected output for [1, 2, 3, 4]: False

# nums = [1, 2, 3, 1]
# new_nums = {}
# has_duplicate = False     

# for i in nums:
#     if i in new_nums:      
#         has_duplicate = True
#     else:
#         new_nums[i] = 1

# print(has_duplicate)      
        

# Question 12: First Unique (Non-Repeating) Character
# Given a string, find and print the FIRST letter that appears only ONCE.
# Expected output for "aabbcde": c

# word = "aabbcde"
# count = {}

# for i in word:
#     if i in count:
#         count[i] += 1
#     else:
#         count[i] = 1


# print(count)

# for i in count:
#     if count[i] == 1:
#        print(i)
#        break 


# for i in word:
#     if i == "c":
#         print(i)
#         break

# Question 13: Two Sum (Classic LeetCode #1)
# Given a list of numbers and a target, print the INDICES of the two numbers
# that add up to the target.
# Expected output for nums = [2, 7, 11, 15], target = 9: [0, 1]

nums = [2, 7, 11, 15]
target = 9

for i in range(len(nums)):
        if nums[i] == target:
            break
        print(i, nums.index(i + nums[i]))
