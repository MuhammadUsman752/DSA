
def normal(arr):
    #first sort the list
    arr.sort()
    n=len(arr)
    ans=[]
    for i in range(0,n):
        start=arr[i][0]
        end=arr[i][1]
        if(ans!=[] and end<=ans[-1][1]):
            continue
        for j in range(i+1,n):
            if(end>=arr[j][0]):
                end=max(arr[j][1],end)
            else:
                break
            temp=[start,end]
        ans.append(temp)
    return ans 
# Time complexity(O(nlogn+2n)) 
# space complexity(O(n))



def optimal(arr):  #this one is optimal solution
    arr.sort()
    n=len(arr)
    ans=[]
    for i in range(0,n):
        if(ans==[] or ans[-1][1]<arr[i][0]):
            ans.append(arr[i])
        else:
            ans[-1][1]=max(ans[-1][1],arr[i][1])
    return ans
#Time complexity: O(nlogn)+O(n)
#space complexity: O(n)



arr=[[1,3],[2,6],[8,9],[9,11],[8,10],[2,4],[15,18],[16,17]]

print(normal(arr))
print(optimal(arr))