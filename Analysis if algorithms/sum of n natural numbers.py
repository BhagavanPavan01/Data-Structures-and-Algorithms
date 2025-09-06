##  First way =================== 

def sum (n):
    sum = 0
    for i in range(1,n+1):
        sum += i
    return sum

n = int(input("Enter the number:"))
sum_of_num = sum(n)
print("Sum of", n ,"natural numbers: ",sum_of_num)

# Second way ================== Simple way and low space complexity

## import math

def sum_n_nat_num (n):
    return n*(n+1)/2

n = int(input("Enter the number:"))
sum_of_total_num = sum_n_nat_num(n)
print("Sum of", n ,"natural numbers: ",sum_of_total_num)



        