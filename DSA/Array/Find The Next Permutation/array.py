#-------------------------------------------------------------------
def Next_permutation(arr,n):
    next_pe=[]
    break_point=-1
    for i in range(n-2,-1,-1):#Finding B.P
        if(arr[i]<arr[i+1]):
            break_point=i
            break
    if(break_point==-1):
        next_pe=arr.reversed()
        return next_pe
    for i in range(n-1,-1,-1):
        if(arr[i]>arr[break_point]):
            arr[i],arr[break_point]=arr[break_point],arr[i]
            break
    next_pe=arr.copy()
    next_pe[break_point+1:]=reversed(next_pe[break_point+1:])
    return next_pe
#Time Complexity= O(n)
#====================================================================

arr=[2,1,5,4,3,0,0]
n=len(arr)
print(Next_permutation(arr,n))