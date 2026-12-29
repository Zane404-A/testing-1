FEE_UP_TO_1H = 1000
FEE_UP_TO_2H = 2000
FEE_UP_TO_3H = 3000
FEE_UP_TO_4H = 4000
EXTRA_HOUR_FEE = 1000

while True:
    vehicle = input("Enter vehicle type (Motorcycle, Car, or Tuktuk): ")
    if vehicle in ["Motorcycle", "Car", "Tuktuk"]:
        break
    print("Invalid vehicle type. Please enter Motorcycle, Car, or Tuktuk.\n")

while True:
    minutes = int(input("Enter parking duration in minutes: "))
    if minutes >= 0:
        break
    print("Invalid duration. Please enter a positive amount.\n")

if minutes <= 60:
    fee = FEE_UP_TO_1H
elif minutes <= 120:
    fee = FEE_UP_TO_2H
elif minutes <= 180:
    fee = FEE_UP_TO_3H
elif minutes <= 240:
    fee = FEE_UP_TO_4H
else:
    extra_hours = (minutes - 240 + 59) // 60
    fee = FEE_UP_TO_4H + (extra_hours * EXTRA_HOUR_FEE)

print("\n--- Parking Receipt ---")
print("Vehicle type:", vehicle)
print("Parking duration:", minutes, "minutes")
print("Total parking fee:", fee, "KHR")