L = [4, 5, 1, 2, 9, 7, 8]
print("Orignal List :", L)

count = 0

for i in L:
    count += i

avg = count/len(L)

print("sum = ", count)
print("average = ", avg)

L.sort()

print("Smallest element is:", L[0])

print("Largest element is:", L[-1])