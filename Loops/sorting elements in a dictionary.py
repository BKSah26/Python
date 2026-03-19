#program to sort elements in a dictionary
dic = {"Charas":1, "Ganja":2, "Chakhna":3, "Sutta":4, "Daaru":5}
l1 = list()
for key in dic:
    l1.append(key)
l1.sort()
sorted_dic = {}
for i in l1:
    sorted_dic[i] = dic[i]
print(sorted_dic)