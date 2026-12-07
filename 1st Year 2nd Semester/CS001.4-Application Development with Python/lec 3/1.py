def details():
    print("nelindu")
    print(40121)
    print("NSBM")

details()

def numbers(num1,num2,num3):
    print(num1)
    print(num2)
    print(num3)
    print((num1+num2+num3)/3)

numbers(10,20,30)

def status(marks):
    if marks>50:
        print("pass")
    else:
        print("fail")

#marks = int(input("marks"))

# status(marks)



def calculate_area_perimeter(width,height):
    area=width+width+height+height
    print("area is-",area)
    perimeter=width*height
    print("perimeter is-",perimeter)

#width=int(input("enter width-"))
#height=int(input("enter height-"))

#calculate_area_perimeter(width,height)



def get_largest(num1,num2,num3):
    max=num1
    if num2>max:

         max=num2

    if num3>max:

        max=num3
    
    return max


#num1=int(input("enter num1-"))
#num2=int(input("enter num2-"))
#num3=int(input("enter num3-"))


#print("max is -",get_largest(num1,num2,num3))


def get_total(num1,num2,num3):
    return num1+num2+num3
   
  
def get_avarage(num1,num2,num3):

    return get_total(num1,num2,num3)/3
    
num1=int(input("enter num1-"))
num2=int(input("enter num2-"))
num3=int(input("enter num3-"))

print("total is -",get_total(num1,num2,num3))     

print("avarage is -",get_avarage(num1,num2,num3))
