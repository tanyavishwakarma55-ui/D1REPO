#RECURSION(tail recursion)(pehle print kiya phir function call kiya)
#987 tak call hoat hai isse jyada fir infinite jata h

# def func(count):

#     if count == 4:
#         return 
#     print("Tanya")
#     count +=1
#     func(count)
    
# func(0)

#HEAD RECURSION(pehle function call hoga phir print hoga)

# def func(count):
#     if count == 4:
#         return
       
#     count +=1
#     func(count) 

#     print("Tanya")    
# func(0)   

#print 1 to N using Recursion

# def func(i,N):
#     if i>N:
#         return
#     print(i)  #TAIL RECURSION
#     func(i+1, N)    
# func(1,4)    
# hum shuru se (1 to N) print krwana chahte hai using head recursion

def func(i):
    if i <1:
        return
    func(i-1)
    print(i)

func(4)    

#parameterized and Functional Recursion

def func(sum, i, N):
    if i>N:
        print(sum)
        return

    func(sum+1, i+1, N)

#1 TO N SUM 
#f(10) = 10 +9+8+7+....+3+2+1 = 55

def func(N):
    if N == 1:
       return 1
    return N + func(N-1)   
func(4)