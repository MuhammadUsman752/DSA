#--------------------------------------------------------
def brute(arr,n):
    max_sum=-999
    for i in range(0,n):
        curr_sum=0
        for j in range(i,n):
            curr_sum+=arr[j]
            max_sum=max(max_sum,curr_sum)
    return f"The maximum sum is {max_sum}"
#Time complexity=O(n^2)

#------------------------------------------------------

def Kadanne(arr,n): #Kadanne Algorithm
    curr_sum=0
    max_sum=-999
    for i in range(0,n):
        if(curr_sum==0):
            start=i
        curr_sum+=arr[i]
        if(curr_sum>max_sum):
            max_sum=curr_sum
            end=i
            start_point=start
        if(curr_sum<0):
            curr_sum=0
    return f"The maximum sum is {max_sum}\nThe index start from {start_point} to the {end}"
#Time complexity= O(n)

#=======================================================

arr=[-2,-3,4,1,-1,-2,1,5,-3]
n=len(arr)
print(brute(arr,n))