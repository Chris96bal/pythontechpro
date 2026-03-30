

while True:
    try:
        kwh = float(input("Enter kwh consumption: "))
        break  # exit loop if input is valid
    except ValueError:
        print("Invalid input. Please enter a float.")


cost = 0

if kwh <= 10:
    cost = kwh * 0.11
elif kwh <= 20:
    cost = (10 * 0.11) + (kwh - 10) * 0.15
elif kwh <= 30:
    cost = (10 * 0.11) + (10 * 0.15) + (kwh - 20) * 0.17
else:
    cost = (10 * 0.11) + (10 * 0.15) + (10 * 0.17) + (kwh - 30) * 0.18

print(f"Total cost: {cost:.2f}")