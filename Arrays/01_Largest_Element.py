#time complexity O(n)
def find_largest(arr):
    max_elem=arr[0]
    for num in arr:
        if num>max_elem:
            max_elem=num
    return max_elem

a=[10,20,300,40,52,99]
#print("Largest element: ",find_largest(a))
#or
print("Largest element: ",max(a)) #max is an inbulit method 
