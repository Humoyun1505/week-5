def zigzag_merge(list1, list2):
    n1 = len(list1)
    n2 = len(list2)
    i = 0
    merged_list = []
    while i < n1 or i < n2:
        if i < n1:
            merged_list.append(list1[i])
        if i < n2:
            merged_list.append(list2[i])
        i = i + 1
    return merged_list

list_a = [1, 2, 3]
list_b = ['A', 'B', 'C']
merged_list = zigzag_merge(list_a, list_b)
print(merged_list)

list_c = [1, 2, 3, 4, 5]
list_d = ['A', 'B', 'C']
merged_list_2 = zigzag_merge(list_c, list_d)
print(merged_list_2)

list_e = [1, 2, 3]
list_f = ['A', 'B', 'C', 'D', 'E']
merged_list_3 = zigzag_merge(list_e, list_f)
print(merged_list_3)
