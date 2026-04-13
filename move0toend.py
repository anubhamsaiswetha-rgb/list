num=[0,1,0,3,12]
result=[]
for nums in num:
    if nums!=0:
        result.append(nums)
zero_count=num.count(0)
result+=[0]*zero_count

print(result)