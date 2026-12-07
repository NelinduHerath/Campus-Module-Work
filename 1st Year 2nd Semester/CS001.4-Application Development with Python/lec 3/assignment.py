name = input("Enter customer name: ")
cust_type = input("Enter customer type (R/B/S): ")
#R - Residential
#B - Business
#S - Student
units = float(input("Enter units consumed: "))
late = input("Paid late? (Y/N): ")

# Unit charge
if units <= 60:
    unit_charge = units * 25
elif units <= 150:
    unit_charge = 60*25 + (units-60)*35
elif units <= 300:
    unit_charge = 60*25 + 90*35 + (units-150)*50
else:
    unit_charge = 60*25 + 90*35 + 150*50 + (units-300)*75

# Discount
discount = 0
if units < 30:
    discount = unit_charge * 0.10
elif cust_type == "S" and units <= 100:
    discount = unit_charge * 0.05


surcharge = unit_charge * 0.15 if cust_type == "B" else 0

net_charge = unit_charge - discount + surcharge


tax = net_charge * 0.05 if net_charge > 10000 else 0

service_charge = 500
subtotal = net_charge + tax + service_charge


late_fee = subtotal * 0.02 if late == "Y" else 0

final_bill = subtotal + late_fee

print("\nCustomer Name:", name)
print("Customer Type:", cust_type)
print("Units Consumed:", units)
print(f"Unit Charge: Rs. {unit_charge:.0f}")
print(f"Discount Amount: Rs. {discount:.0f}")
print(f"Surcharge Amount: Rs. {surcharge:.0f}")
print(f"Tax Amount: Rs. {tax:.2f}")
print(f"Service Charge: Rs. {service_charge}")
print(f"Late Payment Fee: Rs. {late_fee:.2f}")
print(f"Final Bill Amount: Rs. {final_bill:.2f}")