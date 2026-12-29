def binary(arr,n):
    low=0
    high=n-1
    while(low<=high):
        mid=(low+high)//2
        mini=float("inf")
        if(arr[low]<=arr[high]):
            mini=min(arr[low],mini)
            break
        if(arr[low]<=arr[mid]):
            mini=min(arr[low],mini)
            low=mid+1
        else:
            mini=min(arr[mid],mini)
            high=mid-1
        return arr[mini]

#======================================================

arr=[4,5,6,7,1,2,3]
n=len(arr)
print(binary(arr,n))