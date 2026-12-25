#-----------------------------------------------------------------
def firstAppear(arr,n,x):
    low=0
    high=n-1
    fapp=n
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]>=x):
            fapp=mid
            high=mid-1
        else:
            low=mid+1
    return fapp

def lastAppear(arr,n,x):
    low=0
    high=n-1
    lapp=n
    while(low<=high):
        mid=(low+high)//2
        if(arr[mid]>x):
            lapp=mid
            high=mid-1
        else:
            low=mid+1
    return lapp

#================================================================
arr=[2,8,8,8,11,13]
n=len(arr)
x=8
first_appearance=firstAppear(arr,n,x)
if(first_appearance==n or arr[first_appearance] !=x):
    print("Element not found")
else:
    print(f"First appearance: {first_appearance}")
    print(f"Last appearance: {lastAppear(arr,n,x)-1}")
