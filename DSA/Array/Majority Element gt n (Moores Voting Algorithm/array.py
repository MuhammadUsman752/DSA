#--------------------------------------------------
def brute(arr,n):
    for i in range(0,n):
        curr_count=0
        for j in range(0,n):
            if(arr[i]==arr[j]):
                curr_count+=1
        if(curr_count>n//2):
            return f"{arr[i]} is the majority element"
    return "There is not a majority element"  
#Time complexity= O(n^2)

#---------------------------------------------------

def hashing(arr,n):
    hash={}
    for i in range(0,n):
        hash[arr[i]]=hash.get(arr[i],0)+1
    sz=len(hash)
    for key,value in hash.items():
        if(value>n//2):
            return f"{key} is the majority element"
    return "There is not a majority element"  
#Time complexity= O(nlogn+n)
#Space Complexity= O(n)

#---------------------------------------------------

def optimal(arr,n): #Moores Voting Algorithm
    cnt=0
    for i in range(0,n):
        if(cnt==0):
            el=arr[i]
            cnt+=1
        elif(arr[i] != el):
            cnt-=1
        else:
            cnt+=1
    curr_count=0
    for i in range(0,n):
        if(arr[i]==el):
            curr_count+=1
    if(curr_count>n//2):
        return f"{el} is the majority element"
    else:
        return f"no majority element found"

    #Time complexity= O(n)

    
#==================================================

arr=[1,2,4,2,2,6,2]
n=len(arr)
print(optimal(arr,n))