#1

def add_numbers():
    tot = 10 + 20
    print(tot)

add_numbers()

#2
def calculate_area():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    area = l * w
    print(area)

calculate_area()

#3
def simple_interest():
    p=float(input("enter capital"))
    r=float(input("enter the rate in decimal"))
    t=int(input("enter years"))
    interest=p*r*t
    print(interest)
simple_interest()