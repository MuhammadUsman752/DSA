def binary(arr,n):
    low=0
    high=n-1
    index=-1
    mini=float("inf")
    while(low<=high):
        mid=(low+high)//2
        if(arr[low]<=arr[high]):
            if(arr[low]<mini):
                mini=arr[low]
                index=low
            break
        if(arr[low]<=arr[mid]):
            if(arr[low]<mini):
                mini=arr[low]
                index=low
            low=mid+1
        else:
            if(arr[mid]<mini):
                index=mid
                mini=arr[mid]
            high=mid-1
    return index

#======================================================

arr=[4,5,6,7,8,1,2,3]
n=len(arr)
print(binary(arr,n))