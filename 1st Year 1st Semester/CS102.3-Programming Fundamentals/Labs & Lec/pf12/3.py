#adding 2 numbers


def add(x,y):
    tot=x+y
    return tot


#findig the factorial of a number

def fact(num):
    fact=1
    while num >0:
        fact=fact*num
        num=num-1
    return fact
# with parameters/ with argument& with return

#a given number is a prime or not

 #prime number

def prime(num):
    count=1
    fact=0
    while count<=num:
        if num%count==0:
            fact=fact+1
        count=count+1
    if fact>2:
        return "not prime number"
    else:
        return "prime number"
    
