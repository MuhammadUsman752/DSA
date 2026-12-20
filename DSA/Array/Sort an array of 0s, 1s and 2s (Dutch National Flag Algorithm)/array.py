#-----------------------------------------------------------------
def merging(arr,low,mid,high):
    left=low
    right=mid+1
    temp=[]
    while(left<=mid and right<=high):
        if(arr[left]<=arr[right]):
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1
    while(left<=mid):
        temp.append(arr[left])
        left+=1
    while(right<=high):
        temp.append(arr[right])
        right+=1
    for i in range(low,high+1):
        arr[i]=temp[i-low]

def MergeSort(arr,low,high):
    if(low>=high):
            
            return 0
    mid=(low+high)//2
    MergeSort(arr,low,mid)
    MergeSort(arr,mid+1,high)
    merging(arr,low,mid,high)
    #Time complexity=(nlogn)
    #space complexity= O(n)

#----------------------------------------------------------

def secMethod(arr,n):
    count0=0
    count1=0
    count2=0
    for i in range(0,n):#Counting the Each element
        if(arr[i]==0):
            count0+=1
        elif(arr[i]==1):
            count1+=1
        else:
            count2+=1
    for i in range(0,count0):
        arr[i]=0
    for j in range(count0,count0+count1):
        arr[j]=1
    for k in range(count1+count0,n):
        arr[k]=2
    #Time complexity=O(2n)

#------------------------------------------------------------

def optimal(arr,n): #Dutch National Flag algorithm
    low=0
    mid=0
    high=n-1
    while(mid<=high):
        if(arr[mid]==0):
            arr[mid],arr[low]=arr[low],arr[mid]
            mid+=1
            low+=1
        elif(arr[mid]==1):
            mid+=1
        else:
            arr[mid],arr[high]=arr[high],arr[mid]
            high-=1



#==========================================================
arr=[0,1,2,1,1,0,0,2]
n=len(arr)
optimal(arr,n)
print(arr)