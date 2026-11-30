#Remove duplicates from array and return unique elements

def brute(arr):
    unq=[]
    for num in arr:
        if num not in unq:
            unq.append(num)
    return unq

def optimal(arr):
    return set(arr)
arr=[1,1,2,3,4,4,5]
print("Unique ELements",brute(arr.copy()))
print("Unique Elements",optimal(arr))