def anagram(s1,s2):
    d=dict()
    d1=dict()
    if(len(s1)!=len(s2)):
        return False
    for i in s1:
        if(i not in d):
            d[i]=s1.count(i)
            d1[i]=s2.count(i)
    if(d==d1):
        return True
    return False
res=anagram("geeks","eeksgd")
print(res)