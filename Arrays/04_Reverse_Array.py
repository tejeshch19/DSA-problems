def normal(arr):
    n=len(arr)
    num=[]
    for i in range(n):
        num.append(arr[n-i-1])
    return num
def bruteforce(arr):
    n=len(arr) #5
    for i in range(n//2):
        arr[i],arr[n-1-i]=arr[n-1-i],arr[i]
        #5      #1          #5        #1
        #4      #2          #4        #2
    return arr
def optimal(arr):
    return arr[::-1]

arr=[1,2,3,4,5]
    #0 1 2 3 4
print("reverse array: ",normal(arr.copy()))
print("reverse array: ",bruteforce(arr.copy()))
print("reverse array: ",optimal(arr))