data = [1,2,3,3,4,5,7,6,8,8]
unique=[]
for num in data:
    if num not in unique:
        unique.append(num)
print(unique)