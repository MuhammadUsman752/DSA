#-----------------------------------------------
def finding(arr,x,n): #For finding the next Element
    for i in range(n):
        if(arr[i]==x):
            return True
    return False

def brute(arr,n):
    long_seq=1
    for i in range(n):
        x=arr[i]
        count=1
        while(finding(arr,x+1,n)):
            x=x+1
            count+=1
        long_seq=max(count,long_seq)
    return long_seq
#Time complexity= O(n^2)

#--------------------------------------------------

def better(arr,n):
    cparray=sorted(arr)
    last_smallest=float('-inf')
    lon_seq=1
    for i in range(n):
        if(cparray[i]-1==last_smallest):
            count+=1
            last_smallest=cparray[i]
        elif(cparray[i] != last_smallest):
            count=1
            last_smallest=cparray[i]
        lon_seq=max(lon_seq,count)
    return lon_seq
#Time complexity = (nlogn)
#space complexity= O(n) if original array have not to be changed
#------------------------------------------------------

def optimal(arr,n):
    lon_seq=1
    st=set(arr)
    for i in st:
        if (i-1) not in st:
            count=1
            x=i
            while((x+1) in st):
                count+=1
                x=x+1
        lon_seq=max(lon_seq,count)
    return lon_seq

#Time complexity= O(n)
#Space complexity= O(n)

#==================================================

arr=[102,4,100,1,101,3,2,1,1,103,104,105,106]
n=len(arr)
print(better(arr,n))