my_list = [4,1,2,3,2,1,4]
# method 1
my_list = list(set(my_list))
print(my_list)
# method 2
my_list = [1,2,3,2,1,4]
new_list = []
for i in my_list:
    if i not in new_list:
        new_list.append(i)

print(new_list)


# dict = {}
# for num in range(1,6):
#     for i in range(1,11):
#         dict[i] = i*num
#     print(f"{num}: {dict}")


table = {i:{j:i*j for j in range(1,11)} for i in range(1,6)}
# print(table)
for i in table:
    print(f"{i}: {table[i]}")