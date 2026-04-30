# pizza_order_cost.py

# Function to get a valid pizza size from the user
def get_pizza_size():
    while True:
        size = input("Enter pizza size (small/large): ").strip().lower()

        if size in ["small", "large"]:
            return size
        else:
            print("Invalid input. Please enter 'small' or 'large'.")


# Function to get a valid number of toppings from the user
def get_toppings():
    while True:
        try:
            toppings = int(input("Enter number of toppings: "))

            if toppings >= 0:
                return toppings
            else:
                print("Number of toppings cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Function to get a valid delivery distance from the user
def get_distance():
    while True:
        try:
            distance = float(input("Enter delivery distance in miles: "))

            if distance >= 0:
                return distance
            else:
                print("Distance cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Get order details from the user
pizza_size = get_pizza_size()
toppings = get_toppings()
distance = get_distance()

# Determine the base price based on pizza size
if pizza_size == "small":
    base_price = 8
else:
    base_price = 12

# Calculate toppings cost
toppings_cost = toppings * 1

# Calculate delivery fee
if distance == 0:
    delivery_fee = 0
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)

# Calculate total order cost
total_cost = base_price + toppings_cost + delivery_fee

# Display the final order summary
print("\n--- Order Summary ---")
print(f"Pizza size: {pizza_size}")
print(f"Base price: ${base_price:.2f}")
print(f"Toppings cost: ${toppings_cost:.2f}")
print(f"Delivery fee: ${delivery_fee:.2f}")
print(f"Total cost: ${total_cost:.2f}")
