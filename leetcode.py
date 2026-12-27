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
orderlist = [105, 42, 17, 88, 31, 60, 204, 73]
count = 0
for i in orderlist:
    if i % 2 == 0:
        count += 1
        print(i)
print("Count of even numbers:", count)