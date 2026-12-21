#-----------------------------------------------------------

def Brute(arr,n):
    pos=[]
    neg=[]
    for i in range(0,n):
        if arr[i]>=0:
            pos.append(arr[i])
        elif(arr[i]<0):
            neg.append(arr[i])
    for i in range(0,n//2):
        arr[2*i]=pos[i]
        arr[(2*i)+1]=neg[i]
        #Time complexity= O(n)
        #Space complexity= O(n)
        
#----------------------------------------------------------------

def Optimal(arr,n):
    temp=[0]*n
    pos=0
    neg=1
    for i in range(0,n):
        if(arr[i]>=0):
            temp[pos]=arr[i]
            pos+=2
        elif(arr[i]<0):
            temp[neg]=arr[i]
            neg+=2
    return temp
#Time complexity= O(n)
#Space complexity= O(n)


#================================================================

arr=[1,-2,3,-7,9,-4]
n=len(arr)
print(Optimal(arr,n))