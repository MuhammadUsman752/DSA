arr=[4,2,2,6,4]
n=len(arr)
k=6
count=0
for i in range(0,n):
    xor=0
    for j in range(i,n):
        xor=xor^arr[j]
        if(xor==k):
            count+=1
print("the number of sub-arrays with xor is: ",count)


