"""#factorial sequence using loops
n=int(input("give num: "))
fact=1
for i in range(1, n+1):
    fact*=i
print("Factorial: " ,fact)"""

#factorial sequence using recursion
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)
print("Factorial:",factorial(5) )