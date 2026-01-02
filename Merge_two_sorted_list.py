# Q. Merge two sorted lists into one sorted list.(Without using sort())

def merge_two_sorted_list(l1,l2):

    sorted_list = []
    i=0
    j=0
    
    while i < len(l1) and j < len(l2):
        if l1[i]<=l2[j]:
            sorted_list.append(l1[i])
            i += 1
        else:
            sorted_list.append(l2[j])
            j += 1

    if i < len(l1):
        sorted_list.extend(l1[i:])
    if j < len(l2):
        sorted_list.extend(l2[j:])

    return sorted_list

l1 = [1,3,5]
l2 = [2,4,6,7]
print(merge_two_sorted_list(l1,l2))