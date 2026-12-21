def best(arr,n):
    maxProfit=0
    mini=arr[0]
    for i in range(1,n):
        cost=arr[i]-mini
        maxProfit=max(maxProfit,cost)
        mini=min(mini,arr[i])
    return maxProfit
#======================================================

arr=[7,1,5,3,6,4]
n=len(arr)
print(f"The maximum profit is {best(arr,n)}")