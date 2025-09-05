#count the frequency

dic1 = {'coding':2, 'money':3, 'is':2,"purse":1, "pen":2}

print(str(dic1))
k = 2
count = 0
for i in dic1.keys():
    if dic1[i] == k:
        count += 1

print(f"the words has {k} frequency is {count}")