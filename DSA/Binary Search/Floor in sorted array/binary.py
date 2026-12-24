def binarySearch(arr,n,x):#Floor= largest <=x
    low=0
    high=n-1
    floor=-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]<=x):
            floor=arr[mid]
            low=mid+1
        else:
            high=mid-1
    return floor
#Time complexity=O(log base 2 *n)

#==================================================
arr=[1,2,3,5,5,6,7]
x=4
n=len(arr)
print(f"floor: {binarySearch(arr,n,x)}")
