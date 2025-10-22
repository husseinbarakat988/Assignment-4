def insertion_sort(arr):
    for i in range(1,len(arr)):
        j=i
        while j>0 and arr[j-1]>arr[j]:
            arr[j-1],arr[j]=arr[j],arr[j-1]
            j-=1
    return arr    
arr = [18,2,9,15,10,21]
result= insertion_sort(arr)
print(result)