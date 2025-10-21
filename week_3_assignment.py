print("\n=== Gym Class Registration System ===")
print("Enter class level: beginner, intermediate, or advanced\nType 'done' when finished registering\n")
a = ''
s1 = 12; s2 = 15; s3 = 18; s = 0
while True:
    a = input("Enter class level: ")
    if a == 'done': break
    elif a == 'beginner': price = s1
    elif a == 'intermediate': price = s2
    elif a == "advanced": price = s3
    else:
        print("Wrong input!\n")
        continue
    print(f"Price: ${price:.2f}")
    s += price
    print(f"Current total: {s:.2f}\n")

print("\n=== Registration Summary ===")
print(f"Subtotal: ${s:.2f}")
if s > 59:
    print("Multi-Class Discount: -$10.00")
    s -= 10
else: print("Multi-Class Discount: $0.00")
print(f"Final Total: ${s:.2f}")
print("Thank you for registering!\n") 