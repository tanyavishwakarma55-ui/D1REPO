# n = int(input("Enter the number: "))

# a = 0
# b = 1                       (WITHOUT RECURSION) TC = O(N)
# fib = [0,1]
# for i in range(2,n):
#     next_num = fib[i-1] + fib[i-2]
#     fib.append(next_num)

# print(fib[:n])


n = int(input("enter the number: "))
num = n


def fib(num):

    if num<=1:
        return num
    return fib(num -1)+ fib(num-2)   

for i in range(num):
    print(fib(i), end= " ")



