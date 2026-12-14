# I have solved this question by 4 Methods:
# 1st: brute
# 2nd: better(by hashing)
# 3rd: optimal
# 4th: optimal2(By XOR method)

#----------------------------------------------------------


def brute(arr,k):
    n=len(arr)
    missing=-1
    repeating=-1
    for i in range(1,k+1):
        count=0
        for j in range(0,n):
            if(i==arr[j]):
                count+=1
        if(count==0):
            missing=i
        if(count==2):
            repeating=i
        if(missing !=-1 and repeating !=-1):
            break
    print(f"The missing number is {missing}\nThe repeating number is {repeating}")
#Time complexity=O(n)


#--------------------------------------------------------------------


def better(arr,k):
    n=len(arr)
    temp=[0]*(k+1)
    sz=len(temp)
    print(temp)
    missing=-1
    repeating=-1
    for i in range(0,n):
        temp[arr[i]]+=1
    for i in range(1,sz):
        if(temp[i]==0):
            missing=i
        elif(temp[i]==2):
            repeating=i
        if(missing !=-1 and repeating !=-1):
            break
    print(f"The missing number is {missing}\nThe repeating number is {repeating}")
#Time complexity= O(2n)
#Space complexit= O(n)


#----------------------------------------------------------------------------------------


def optimal(arr,k):#Sum of natural numbers method
    sn=(k*(k+1))//2 #Sum of k natural numbers
    s2n = (k * (k + 1) * (2 * k + 1)) // 6 #sum of square of k natural numbers
    s1=0
    s2=0
    for val in arr:
        s1+=val
        s2+=val*val
    val1=s1-sn #1st equation
    if(val1==0):
        print("no missing and repeating number is found")
        return
    val2=s2-s2n
    val2=val2//val1 #2nd equation
    x=(val1+val2)//2
    y=val2-x
    count=0
    for it in arr:
        if(x==it):
            count+=1
    if(count==0):
        missing=x
        repeating=y
    else:
        missing=y
        repeating=x
    print(f"The missing number is {missing}\nThe repeating number is {repeating}")
    #Time Complexity= O(2n)



#--------------------------------------------------------------------------------


def optimal2(arr,k):#XOR Method
    xr=0
    n=len(arr)
    for i in range(0,n):
        xr=xr^arr[i] #XOR of arr elements
        xr=xr^i+1 #XOR of k natural numbers
    changed_bit=0
    while(1): #Finding where the bit is change
        if((xr & (1<<changed_bit)) !=0):
            break
        changed_bit+=1
    zero=0
    one=0
    for i in range(0,n):#Distributing the elements of arr
        if((arr[i] & (1<<changed_bit)) !=0):#Family of 1
            one=one^arr[i]
        else:   #Family of 0
            zero=zero^arr[i]

    for i in range(1,k+1):#Distributing the elements of 1st k natural numbers
        if((i & (1<<changed_bit)) !=0):#Family of 1
            one=one^i
        else:  #Family of 0
            zero=zero^i
    count=0
    for it in arr:
        if(zero==it):
            count+=1
    if(count==0):
        missing=zero
        repeating=one
    else:
        missing=one
        repeating=zero
        print(f"The missing number is {missing}\nThe repeating number is {repeating}")


#------------------------------------------------------------------------------------------
k=6
arr=[4,3,2,6,2,1]
