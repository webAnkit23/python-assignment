text = input("enter the string ")
mask = input("enter mask to replace ")
words = text.split()

new_words =[]
odd_info= []

for i in range(len(words)):
    if (i) % 2 == 0:
        new_words.append(mask)
        odd_info.append(words[i])
    else:
        new_words.append(words[i])

print(" ".join(new_words))
print(" ".join(odd_info))