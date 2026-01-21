
# ---------------------------------------------------------
# 1. String Example
# Matching a string command
# ---------------------------------------------------------
print("--- String Example (Match-Case) ---")
command = "start"

match command:
    case "start":
        print("System starting...")
    case "stop":
        print("System stopping...")
    case "restart":
        print("System restarting...")
    case _:
        print(f"Unknown command: {command}")


# ---------------------------------------------------------
# 2. Number Example
# Matching HTTP status codes
# ---------------------------------------------------------
print("\n--- Number Example (Match-Case) ---")
http_status = 404

match http_status:
    case 200:
        print("Success (200)")
    case 400:
        print("Bad Request (400)")
    case 404:
        print("Not Found (404)")
    case 500:
        print("Internal Server Error (500)")
    case _:
        print(f"Other status code: {http_status}")


# ---------------------------------------------------------
# 3. List Example
# Matching a list structure (Command pattern)
# ---------------------------------------------------------
print("\n--- List Example (Match-Case) ---")
# Examples: ["quit"], ["load", "file.txt"], ["save", "file.txt", "backup"]
user_input = ["load", "data.csv"]

match user_input:
    case ["quit"]:
        print("Quitting application.")
    case ["load", filename]:
        print(f"Loading file: {filename}")
    case ["save", filename, *options]: # *options matches remaining items
        print(f"Saving {filename} with options: {options}")
    case _:
        print("Invalid command format.")


# ---------------------------------------------------------
# 4. Dictionary Example
# Matching dictionary keys and values
# ---------------------------------------------------------
print("\n--- Dictionary Example (Match-Case) ---")
response = {"status": "error", "code": 403, "message": "Forbidden"}

match response:
    case {"status": "success", "data": data}:
        print(f"Operation successful. Data: {data}")
    case {"status": "error", "message": msg}:
        print(f"Operation failed with message: {msg}")
    case _:
        print("Unknown response format.")


# ---------------------------------------------------------
# 5. Set Example
# Matching sets (Note: Sets are unordered, so we often use guards)
# ---------------------------------------------------------
print("\n--- Set Example (Match-Case) ---")
permissions = {"read", "write"}

match permissions:
    case p if "admin" in p:
        print("Admin access granted.")
    case p if "write" in p and "read" in p:
        print("Read/Write access granted.")
    case p if "read" in p:
        print("Read-only access granted.")
    case _:
        print("No Access.")


# ---------------------------------------------------------
# 6. Tuple Example
# Matching tuple coordinates
# ---------------------------------------------------------
print("\n--- Tuple Example (Match-Case) ---")
point = (0, 5)

match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"Y-axis at {y}")
    case (x, 0):
        print(f"X-axis at {x}")
    case (x, y):
        print(f"Point at ({x}, {y})")
    case _:
        print("Not a 2D point")
