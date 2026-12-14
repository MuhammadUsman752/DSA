def Brute(arr1,arr2):
    n=len(arr1)
    m=len(arr2)
    temp=[0]*(n+m)
    left=0
    right=0
    index=0
    while(left<n and right<m):
        if(arr1[left]<=arr2[right]):
            temp[index]=arr1[left]
            left+=1
            index+=1
        else:
            temp[index]=arr2[right]
            right+=1
            index+=1
    while(left<n):
         temp[index]=arr1[left]
         left+=1
         index+=1
    while(right<m):
        temp[index]=arr2[right]
        right+=1
        index+=1
    for i in range(0,n+m):
        if i<n:
            arr1[i]=temp[i]
        else:
            arr2[i-n]=temp[i]
    #Time complexity: O(n+m)+O(n+m)
    #Space complexity: O(n+m)

        
def optimal(arr1,arr2):
    n=len(arr1)
    m=len(arr2)
    left=n-1
    right=0
    while(left>=0 and right<m):
        if(arr1[left]>arr2[right]):
            arr1[left],arr2[right]=arr2[right],arr1[left]
            left-=1
            right+=1
        else:
            break
    arr1.sort()
    arr2.sort()
    #Time Complexity: O(min(n,m))+O(nlogn)+O(mlogm)
    #space complexity:O(1)



def swap_el(arr1,arr2,left,right):
    if(arr1[left]>arr2[right]):
        arr1[left],arr2[right]=arr2[right],arr1[left]


def optimal2(arr1,arr2): #This one is derived from shell sort
    n=len(arr1)
    m=len(arr2)
    length=n+m
    gap=(length//2)+(length%2)
    while(gap>0):
        left=0
        right=left+gap
        while(right<length):
            #arr1,arr2
            if(left<n and right>=n):
                swap_el(arr1,arr2,left,right-n)
            #arr2,arr2
            elif(left>=n):
                swap_el(arr2,arr2,left-n,right-n)
            #arr1,arr1
            else:
                swap_el(arr1,arr1,left,right)
            left+=1
            right+=1
        if(gap==1):
            break
        gap=(gap//2)+(gap%2)
        
    #Time Complexity: O(log2(n+m))* O(n+m)
    #space Complexity: O(1)


arr1=[1,3,5,7]
arr2=[0,2,6,8,9]
optimal2(arr1,arr2)
print(arr1,arr2)
