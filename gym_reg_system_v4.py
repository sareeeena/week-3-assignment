print('=== Gym Registration System ===')
print('Enter class level: beginner, intermediate, or advanced')
print("Type 'done' when finished registering\n")
beginner_price=12
intermediate_price=15
advanced_price=18
total=0
discount=0

while True:
    class_level=input("Enter class level: ")
    if class_level == 'done':
        break
    elif class_level == 'beginner':
        print(f"Price: ${beginner_price:.2f}")
        total=total+beginner_price
    elif class_level == "intermediate":
        print(f"Price: ${intermediate_price:.2f}")
        total=total+intermediate_price
    elif class_level == "advanced":
        print(f"Price: {advanced_price:.2f}")
        total=total+advanced_price
    print(f"Current total: ${total:.2f}\n")

print()
print("=== Registration Summary ===")
print(f"Subtotal: ${total:.2f}")

if total >=60:
    discount=10
total1=total-discount
print(f"Multi-Class Discount: -${discount:.2f}")
print(f"Final total: ${total1:.2f}")
print("Thank you for registering!")
