def maxSubarraySum(arr):
    sum=0
    msum=-99999
    for i in arr:
        sum=sum+i
        msum=max(msum,sum)
        if(sum<0):
            sum=0
    return msum
result=maxSubarraySum([-2,-4])
print(result)