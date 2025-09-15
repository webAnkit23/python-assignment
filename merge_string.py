s1 = input("enter first string ")
s2 = input("enter second string ")
merge_string = []

for i in range(min(len(s1),len(s1))):
    merge_string.append(s1[i])
    merge_string.append(s2[i])

merge_string.append(s1[len(s2):]) 
merge_string.append(s2[len(s1):])

print("".join(merge_string))