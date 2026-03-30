n = input("Enter a 4-digit integer: ")

# Check if input is empty
if n == "":
    print("Error: Input cannot be empty.")

# Check if input contains only digits
elif not n.isdigit():
    print("Error: Input must be an integer (no letters or symbols).")

# Check if it is exactly 4 digits
elif len(n) != 4:
    print("Error: Input must be exactly 4 digits.")

a = n[0] 
b = n[1]
c = n[2]
d = n[3] 

print(d + b + c + a)


# Incomplete