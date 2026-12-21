#----------------------------------------------------------------
def arrange(arr,n):
    pos=[]
    neg=[]
    for i in range(0,n):
        if(arr[i]>=0):
            pos.append(arr[i])
        elif(arr[i]<0):
            neg.append(arr[i])
    if(len(pos)>len(neg)):
        m=len(neg)
        for i in range(0,m):
            arr[2*i]=pos[i]
            arr[(2*i)+1]=neg[i]
        next=m*2
        l=len(pos)
        for i in range(m,l):
            arr[next]=pos[i]
            next+=1
    else:
        m=len(pos)
        for i in range(0,m):
            arr[2*i]=pos[i]
            arr[(2*i)+1]=neg[i]
        next=m*2
        l=len(neg)
        for i in range(m,l):
            arr[next]=neg[i]
            next+=1
#Time complexity= O(2n)
#===============================================================

arr=[1,2,-3,-4,5,-6,7,8]
n=len(arr)
arrange(arr,n)
print(arr)