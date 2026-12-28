#--------------------------------------------------
def changeRow(arr,n,col):
    for i in range(0,n):
        arr[i][col]=0

def changeCol(arr,m,row):
    for j in range(0,m):
        arr[row][j]=0

def brute(arr,n,m):
    for i in range(0,n):
        for j in range(0,m):
            if(arr[i][j]==0):
                arr[i][j]=-1

    for i in range(0,n):
        for j in range(0,m):
            if(arr[i][j]==-1):
                changeRow(arr,n,i)
                changeCol(arr,m,j)
#Time complexity= O((nxm)+(nxm)x(n+m))

#-------------------------------------------------------

def better(arr,n,m):
    row=[0]*n
    col=[0]*m
    for i in range(0,n):
        for j in range(0,m):
            if arr[i][j]==0:
                row[i]=1
                col[j]=1
    for i in range(0,n):
        for j in range(0,m):
            if(row[i]==1 or col[j]==1):
                arr[i][j]=0
    #Time complexity= O(nxm)
    #Space complexity= O(n+m)

#-------------------------------------------------------

def optimal(arr,n,m):
    col0=1
    for i in range(0,n):
        for j in range(0,m):
            if(arr[i][j]==0):
                if(j != 0):
                    arr[i][0]=0
                    arr[0][j]=0
                else:
                    col0=0
    for i in range(1,n):
        for j in range(1,m):
            if(arr[i][0]==0 or arr[0][j]==0):
                arr[i][j]=0
    if col0==0:
        for i in range(0,n):
            arr[i][0]=0
    if arr[0][0]==0:
        for j in range(0,m):
            arr[0][j]=0
#Time complexity= O((nxm)+n+m)

#=====================================================

arr=[[1,1,1,1],
     [1,0,0,1],
     [1,1,0,1],
     [1,1,1,1]]
n=len(arr)
m=len(arr[0])
optimal(arr,n,m)
print(arr)