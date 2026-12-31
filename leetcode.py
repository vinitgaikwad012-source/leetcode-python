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
