def brute(arr,n,k):
    for i in range(0,n):
        curr_sum=0
        for j in range(i+1,n):
            curr_sum+=arr[i]+arr[j]
            if(curr_sum==k):
                return f"Elements at indexes are {i},{j}"
    return "There are not two elements which gives sum = k"
#Time Complexity= O(n^2)

#---------------------------------------------------------

def hashing(arr,n,k):
    hash={}
    rem=0
    for i in range(0,n):
        rem=k-arr[i]
        if(hash.get(rem)):
            return f"The elements at indexes are {i}, {hash[rem]}"
        hash[arr[i]]=i
    return "There are not two elements which gives sum = k"
#Time complexity=O(nlogn)
#Space complexity=O(n)

#----------------------------------------------------------

def optimal(arr,n,k):
    arr.sort()
    left=0
    right=n-1
    while(left<=right):
        curr_sum=arr[left]+arr[right]
        if(curr_sum==k):
            return "We found the two elements"
        elif(curr_sum>k):
            right-=1
        else:
            left+=1
    return "There are not two elements which gives sum = k"
#Time complexity= O(nlogn)
#Space complexity= O(1)

#======================================================
arr=[1,5,8,3,12,15]
n=len(arr)
k=13
print(brute(arr,n,k))
print(hashing(arr,n,k))
print(optimal(arr,n,k))