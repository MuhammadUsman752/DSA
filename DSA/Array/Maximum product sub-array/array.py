#I solved this problems by two methods
# 1-Brute
# 2-Optimal

def brute(arr):
    n=len(arr)
    maximum=-99999
    for i in range(0,n):
        product=1
        for j in range(i,n):
            product*=arr[j]
            maximum=max(product,maximum)
    return maximum
# Time complexity= O(n^2)
#---------------------------------------------------------

def optimal(arr):
    n=len(arr)
    maximum=-9999
    prefix=1
    suffix=1
    for i in range(0,n):
        if(prefix==0):
            prefix=1
        if(suffix==0):
            suffix=1
        prefix*=arr[i]
        suffix*=arr[n-i-1]
        maximum=max(maximum,max(prefix,suffix))
    return maximum
# Time complexity=O(n)
        


#==========================================================

arr=[2,3,-2,4]
print(f"The maximum product sum is {brute(arr)}")
print(f"The maximum product sum is {optimal(arr)}")
