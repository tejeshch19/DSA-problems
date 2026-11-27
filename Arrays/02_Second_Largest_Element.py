#time complexity for brurteforce: O(nlogn)
def bruteforce(arr):
    sorted_arr= sorted(arr,reverse=True)
    if(arr==arr[0]):
        return arr[0]
    return sorted_arr[1]
#time complexity for optimalway:O(n)
def optimalway(arr):
    largest=secondlargest=float("-inf")
    for num in arr:
        if(num>largest):
            secondlargest=largest
            largest=num
        elif(num>secondlargest and num!=largest):
            secondlargest=num
    if(secondlargest!=float("-inf")):
        return secondlargest
    return "None"

arr=[22,5]
print("second largest: ",bruteforce(arr))
print("second largest: ",optimalway(arr))