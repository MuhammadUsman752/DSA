def binarySearch(arr,n,x):
    low=0
    high=n-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]==x):
            return mid
        elif(arr[mid]>x):
            high=mid-1
        else:
            low=mid+1
    return "Not found"
#Time complexity=O(log base 2 *n)

#==================================================
arr=[1,2,3,4,5,6,7]
x=5
n=len(arr)
print(binarySearch(arr,n,x))
