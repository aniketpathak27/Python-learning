nums = list(map(int,input("Enter the numbers\n").split()))

for i in range(1,len(nums)):
    key = nums[i]
    j= j-i
    while j>=0 and nums[j]>key:
        nums[j+1] = nums[j]
        j -= 1
        nums[j+1] = key

largest = nums[-1]
for i in range(len(nums)-2, -1):
    if nums[i] != largest:
        print("second largest=", nums[i])
        break
else:
    print("no second largest number")