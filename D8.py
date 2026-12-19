#BUBBLE SORT  (ADJACENT SWAPS)
# nums = [5,1,6,8,2,4,9]

# n = len(nums)
# for i in range(n-2, -1, -1 ):
#     for j in range(0, i+1):
#         if nums[j]>nums[j+1]:
#             nums[j], nums[j+1] = nums[j+1], nums[j]



a = [5,1,6,8,2,4,9]

n = len(a)

while n>0:
    for i in range(0,n-1):
        if a[i]>a[i+1]:
            a[i], a[i+1] = a[i+1], a[i]

    n= n -1  
print(a)              




           






