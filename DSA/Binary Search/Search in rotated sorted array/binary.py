def binarySearch(arr,n,x):
    low=0
    high=n-1
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]==x):
            return mid
        if(arr[mid]  ==arr[low] and arr[mid]==arr[high]):
            low+=1
            high-=1
            continue
        if(arr[mid]>=arr[low]):
            if(arr[low]<=x and x<=arr[mid]):
                high=mid-1
            else:
                low=mid+1
        else:
            if(arr[mid]<=x and x<=arr[high]):
                low=mid+1
            else:
                high=mid-1
    return "Not found"
#Time complexity=O(log base 2 *n)

#==================================================
arr=[7,8,9,1,2,3,4,5]
x=4
n=len(arr)
print(binarySearch(arr,n,x))
