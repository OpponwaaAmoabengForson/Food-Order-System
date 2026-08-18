name = input("Enter your name: ")
food = input("What food will you like to order? ")
drink = input("What drink will you like to order? ")
portion = input("What portion size would you like? ")
quantity = input("How many portions would you like? ")
location = input("Enter your delivery location: ")
phone_number = input("Enter your phone number: ")
instructions = input("Enter any special instructions for your food: ")
delivery = input("How should it be delivered to you? ")

print()
print("===================================")
print("FOOD ORDER")
print("===================================")
print()

print("Customer Name:          "+ name)
print("Food:                   "+ food)
print("Drink:                  "+ drink)
print("Portion Size:           "+ portion)
print("Quantity:               "+ quantity)
print("Location:               "+ location)
print("Phone Number:           "+ phone_number)
print("Special Instructions:   "+ instructions)
print("Delivery Method:        "+ delivery)

print()
print("=========================================================")

confirmation ="Hello " + name + ", your order for " + quantity + " " + portion + " portions of " + food + " with " + drink + " has been received."

print(confirmation)
print("Thank you, " + name + "!")
print("=========================================================")
