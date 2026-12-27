# que no-1
# orderlist = [100, 20, 150, 200, 250, 300]
# total = 0
# for order in orderlist:
#     if order >= 100:
#         total = total + order
# print(total)


orderlist = [100, 20, 150, 200, 250, 300, 80]
biggest = orderlist[0]      

for i in orderlist:
    if i > biggest:         
        biggest = i         

print(biggest)
    