def removeDuplicates(nums):
    k=1
    for i in range(1,len(nums)):
        if (nums[i] != nums[i-1]):
            nums[k]=nums[i]
            k+=1
        print(f"iterations: {i} \n K:{k} \n nums:{nums}\n")


nums=[1,1,2]
print("before",nums)
removeDuplicates(nums)
print("after",nums)

        