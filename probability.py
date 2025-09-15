paragraph = input("enter paragraph ").lower()

words = paragraph.split()

freq = {}

for word in words:
       if word in freq:
              freq[word] +=1
       else:
              freq[word] = 1

total_words = len(words)
for word in freq:
    print("freqeuncy of ",word," is ",freq[word])
    print("probability of " , word ," is ", freq[word]/total_words)