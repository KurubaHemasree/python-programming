print(" SUPERMARKET BILLING SYSTEM ")

name = input("Enter customer name: ")

print("\nAvailable Products")
print("1. Rice      - Rs.60")
print("2. Sugar     - Rs.45")
print("3. Milk      - Rs.30")
print("4. Oil       - Rs.150")
print("5. Biscuits  - Rs.20")
print("0. Exit")

total = 0

while True:
    choice = int(input("\nEnter your choice: "))

    if choice == 0:
        break

    elif choice == 1:
        price = 60

    elif choice == 2:
        price = 45

    elif choice == 3:
        price = 30

    elif choice == 4:
        price = 150

    elif choice == 5:
        price = 20

    else:
        print("Invalid choice!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
    else:
        amount = price * quantity
        total = total + amount

        print("Product Amount: Rs.", amount)

print("\nCUSTOMER BILL ")
print("Customer Name:", name)
print("Total Amount: Rs.", total)

if total >= 500:
    discount = total * 0.10
else:
    discount = 0

final_amount = total - discount

print("Discount: Rs.", discount)
print("Final Amount: Rs.", final_amount)
