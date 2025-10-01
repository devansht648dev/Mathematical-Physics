def factorial(n):
    if n<0:
        return"Factorial not defined for negative numbers"
    elif n == 0 or n==1 :
        return 1
    else:
        return n * factorial(n-1)
    #Example usage
m=3 # no. of red balls
n=4 # no. of blue balls
w=factorial(m+n)//(factorial(m)*factorial(n))#no. of ways to arrange
print("Number of red balls=",m)
print("Number of blue balls=",n)
print("~"*66)
print("Number of ways red and blue can be arranged=",w)
