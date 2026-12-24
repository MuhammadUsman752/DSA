def binarySearch(arr,n,x):
    low=0
    high=n-1
    upperBound=n
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]>x):
            upperBound=mid
            high=mid-1
        else:
            low=mid+1
    return upperBound
#Time complexity=O(log base 2 *n)

#==================================================
arr=[1,2,3,4,5,5,6,7]
x=5
n=len(arr)
print(f"Upper Bound: {binarySearch(arr,n,x)}")
