# I have solved this question by 2 Methods
# 1-brute
# 2-Optimal(By merge Sort)


#--------------------------------------------------------

def merging(arr,low,mid,high):
    count=0
    left=low
    right=mid+1
    temp=[]
    while(left<=mid and right<=high):
        if(arr[left]<=arr[right]):
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            count+=mid-left+1 #Counting our inversions
            right+=1
    while(left<=mid):
        temp.append(arr[left])
        left+=1
    while(right<=high):
        temp.append(arr[right])
        right+=1
    for i in range(low,high+1):
        arr[i]=temp[i-low]
    return count
def optimal(arr,low,high):
    count=0
    if(low>=high):
        return 0
    mid=(low+high)//2
    count+=optimal(arr,low,mid)
    count+=optimal(arr,mid+1,high)
    count+=merging(arr,low,mid,high)
    return count
#Time complexity=O(nlogn) Space complexity=O(n)




#------------------------------------------



def brute(arr):
    n=len(arr)
    count=0
    for i in range(0,n):
        for j in range(i+1,n):
            if(arr[i]>arr[j]):
                count+=1
    return count 

#Time complexity= O(n^2)




#-----------------------------------------------------

arr=[5,3,2,4,1]
n=len(arr)
print(optimal(arr,0,n-1))