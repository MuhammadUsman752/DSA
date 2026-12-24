def binarySearch(arr,n,x):#Ceil= smallest >=x
    low=0
    high=n-1
    ceil=-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]>=x):
            ceil=arr[mid]
            high=mid-1
        else:
            low=mid+1
    return ceil
#Time complexity=O(log base 2 *n)

#==================================================
arr=[1,2,3,5,5,6,7]
x=4
n=len(arr)
print(f"ceil: {binarySearch(arr,n,x)}")
