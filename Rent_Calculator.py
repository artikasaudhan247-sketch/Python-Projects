# Input we need from the user
#total food ordered for snacking
# Electricity units spend
#charge per unit
# Persons living in room/flat

#output
# total amount you have to pay

rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food ordered = "))
Electricity = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
persons = int(input("Enter the number of persons living in room/flat = "))


total_bill = Electricity * charge_per_unit
output = (food + rent + total_bill) // persons
print("Each person will pay = ", output)