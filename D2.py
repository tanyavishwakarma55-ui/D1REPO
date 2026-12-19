# def func(N):
#     if N == 1:
#        return 1
#     return N + func(N-1)   
# print(func(4))

# # TC = O(N)
# # SC = O(N) [stack space]


# # FACTORIAL OF A NUMBER
# def fact(N):
#     if  N == 1 or N == 0:
#         return 1
#     return (N * fact(N-1))
# result = fact(5) 
# print(result)      
        

# reversing an array using recursion


# arr = [10,20,30,40]
# def func(arr, start, end):
#     if start >= end:
#         return 
#     arr[start] , arr[end] = arr[end], arr[start]
#     func(arr, start + 1, end - 1)   
# func(arr, 0 , len(arr)-1)    
# print(arr) 

#USING WHILE LOOP

arr = [10,20,30,40]
start = 0
end = len(arr)- 1

while start < end:
    arr[start], arr[end] = arr[end], arr[start]
    start +=1
    end-=1
print(arr)    
     
     
     
