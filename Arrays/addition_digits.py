def singleDigit(num):
    sum=0
    while(num>0):
        rem=num%10
        sum=sum+rem
        num=num//10
        if(num<=0 and sum>=10):
            num=sum
            sum=0
    return sum
result=singleDigit(98)
print(result)