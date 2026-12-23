#-----------------------------------------------------------

def brute(arr,n):
    leaders=[]
    for i in range(n):
        flag=0
        for j in range(i+1,n):
            if(arr[i]<arr[j]):
                flag=1
                break
        if flag==0:
            leaders.append(arr[i])
    return leaders
#Time Complexity= O(n^2)

#-----------------------------------------------------------

def optimal(arr,n):
    leaders=[]
    maxi=float('-inf')
    for i in range(n-1,-1,-1):
        if(arr[i]>maxi):
            leaders.append(arr[i])
            maxi=arr[i]
    return leaders
#Time complexity= O(n)


#===========================================================
 
arr=[10,22,12,3,0,6]
n=len(arr)
print(f"The leaders are: {optimal(arr,n)}" )