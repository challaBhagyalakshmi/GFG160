def getSecondLargest(arr):
    max=float('-inf')
    for i in arr:
        if(max<i):
            sec_max=max
            max=i
        elif(sec_max<i and i!=max):
            sec_max=i
    if(sec_max==float('-inf')):
        return -1
    return sec_max
result=getSecondLargest([12, 35, 1, 10, 34, 1,67])
print(result)