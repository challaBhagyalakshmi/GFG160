def reverseArray(arr):
    i=0
    j=len(arr)-1
    while(i<j):
        temp=arr[i]
        arr[i]=arr[j]
        arr[j]=temp
        i=i+1
        j=j-1
    return arr
res=reverseArray([1,2,3,4,5])
print(res)