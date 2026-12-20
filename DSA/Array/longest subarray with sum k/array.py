def brute(arr,k):
    maxLen=-99
    n=len(arr)
    for i in range(0,n):
        curr_sum=0
        for j in range(i,n):
            curr_sum+=arr[j]
            if(curr_sum==k):
                maxLen=max(maxLen,(j-i+1))
    return maxLen
# Time Complexity= O(n^2)
#----------------------------------------------------------------------

def optimal(arr,k):
    n=len(arr)
    left=0
    right=0
    curr_sum=0
    maxLen=-99
    while(right<n):
        curr_sum += arr[right]
        while(left<=right and curr_sum>k):
            curr_sum-=arr[left]
            left+=1
        if(curr_sum==k):
            maxLen=max(maxLen,(right-left+1))
        right+=1
    return maxLen
#Time complexity= O(2n)
    

#======================================================================
arr=[1,2,3,1,1,1,4,2,3]
k=6
print(f"the longest subarray with sum = k is {brute(arr,k)}")
print(f"the longest subarray with sum = k is {optimal(arr,k)}")