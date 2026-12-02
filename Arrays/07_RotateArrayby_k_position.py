def brute(arr,k):
    n=len(arr)
    rotation=k%n
    for _ in range(rotation):
        last_elem=arr.pop()
        arr.insert(0,last_elem)
    print(f"k= {k}, rotation={rotation},arr={arr} ")
    return arr
    
def optimal(arr,k):
    k=k%len(arr)
    return arr[-k:] + arr[:-k]






arr=[1,2,3,4,5]
k=2
print("bruteforce way: ",brute(arr,k))
print("optimalway: ",optimal(arr,k))