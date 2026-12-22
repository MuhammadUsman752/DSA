#-------------------------------------------------
def permutation(arr,n,ds,flag,per):
    if(len(ds)==len(arr)):
        per.append(ds.copy())
        return
    for i in range(n):
        if(not flag[i]):
            ds.append(arr[i])
            flag[i]=1
            permutation(arr,n,ds,flag,per)
            ds.pop()
            flag[i]=0
    return per
#=================================================

arr=[1,2,3]
per=[]
ds=[]
n=len(arr)
flag=[0]*n
print(permutation(arr,n,ds,flag,per))