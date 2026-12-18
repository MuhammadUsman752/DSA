#I solved this question by two methods
# 1-By Brute
# 2-Optimal(By merge sort)

def brute(arr):
    n=len(arr)
    count=0
    for i in range(0,n):
        for j in range(i+1,n):
            if(arr[i]>2*arr[j]):
                count+=1
    return count
    # Time complexity: O(n^2)

#------------------------------------------------------------------------------------
def countPairs(arr,low,mid,high):
    right=mid+1
    count=0
    for i in range(low,mid+1):
        while(right<=high and arr[i]> 2*arr[right]):
            right+=1
        count+=(right-(mid+1))
    return count
def merging(arr,low,mid,high):
    left=low
    right=mid+1
    temp=[]
    while(left<=mid and right<=high):
        if(arr[left]<=arr[right]):
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1
    while(left<=mid):
        temp.append(arr[left])
        left+=1
    while(right<=high):
        temp.append(arr[right])
        right+=1
    for i in range(low,high+1):
        arr[i]=temp[i-low]
def optimal(arr,low,high):
    count=0
    if(low>=high):
        return 0
    mid=(low+high)//2
    count+=optimal(arr,low,mid)
    count+=optimal(arr,mid+1,high)
    count+=countPairs(arr,low,mid,high) #Function for counting pairs
    merging(arr,low,mid,high)
    return count
#Time complexity=O(2nlogn) Space complexity=O(n)


#=======================================================================

arr=[40,25,19,12,9,6,2]
n=len(arr)
print(f"The numbers of reverse pairs are: {brute(arr)}")
print(f"The numbers of reverse pairs are: {optimal(arr,0,n-1)}")