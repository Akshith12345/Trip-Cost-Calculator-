print("Trip Fuel Calculator ")

mileage = float(input("Enter vehicle mileage (km per litre/kg): "))
fuel_type = input("Enter fuel type (Petrol/Diesel/CNG/Electric): ")
distance = float(input("Enter distance to travel (km): "))
amount = float(input("Enter Cost Of Fuel per litre (km): "))

fuel_needed = distance / mileage
cost = fuel_needed * amount

print("\n----- Result -----")
print(f"Fuel Type: {fuel_type}")
print(f"Distance: {distance} km")
print(f"Mileage: {mileage} km per litre/kg")
print(f"Fuel Needed: {fuel_needed:.2f} litres/kg")
print(f"Cost: {cost:.2f} ₹")