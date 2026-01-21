
# ---------------------------------------------------------
# 1. String Example
# Checking the content of a string variable
# ---------------------------------------------------------
print("--- String Example ---")
user_role = "alpha"

if user_role == "alpha":
    print("Access verification: Full access granted.")
elif user_role == "editor":
    print("Access verification: Edit access granted.")
else:
    print("Access verification: Read-only access.")


# ---------------------------------------------------------
# 2. Number Example
# Checking the value of a number (Positive, Negative, Zero)
# ---------------------------------------------------------
print("\n--- Number Example ---")
temperature = -5

if temperature > 0:
    print(f"The temperature is {temperature} degrees (Positive).")
elif temperature < 0:
    print(f"The temperature is {temperature} degrees (Negative).")
else:
    print("The temperature is 0 degrees.")


# ---------------------------------------------------------
# 3. List Example
# Checking list length or contents
# ---------------------------------------------------------
print("\n--- List Example ---")
shopping_cart = ["apples", "bananas", "milk"]

if len(shopping_cart) == 0:
    print("Your cart is empty.")
elif "milk" in shopping_cart:
    print(f"Cart has {len(shopping_cart)} items, and includes milk.")
else:
    print(f"Cart has {len(shopping_cart)} items, but no milk.")


# ---------------------------------------------------------
# 4. Dictionary Example
# Checking for keys in a dictionary
# ---------------------------------------------------------
print("\n--- Dictionary Example ---")
user_settings = {"theme": "dark", "notifications": True}

if "theme" not in user_settings:
    print("Theme not set, using default.")
elif user_settings["theme"] == "dark":
    print("Applying dark mode styles.")
else:
    print("Applying light mode styles.")


# ---------------------------------------------------------
# 5. Set Example
# Checking for membership or subset relationships
# ---------------------------------------------------------
print("\n--- Set Example ---")
required_permissions = {"read", "write", "execute"}
user_permissions = {"read", "write"}

if user_permissions == required_permissions:
    print("User has all required permissions.")
elif user_permissions.issubset(required_permissions):
    print("User has partial permissions.")
else:
    print("User has extra or invalid permissions.")


# ---------------------------------------------------------
# 6. Tuple Example
# Checking tuple elements (immutable coordinates example)
# ---------------------------------------------------------
print("\n--- Tuple Example ---")
coordinates = (10, 20)

if coordinates == (0, 0):
    print("Location is at the origin.")
elif coordinates[0] > 0 and coordinates[1] > 0:
    print(f"Location {coordinates} is in Quadrant I.")
else:
    print(f"Location is at {coordinates}.")
