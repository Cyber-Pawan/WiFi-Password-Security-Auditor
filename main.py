
def check_wifi_password(password):

    score = 0

    # Length Check
    if len(password) >= 8:
        score += 1

    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1

    # Lowercase Check
    if any(char.islower() for char in password):
        score += 1

    # Number Check
    if any(char.isdigit() for char in password):
        score += 1

    # Special Character Check
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

    if any(char in special_chars for char in password):
        score += 1

    # Final Result
    if score == 5:
        return "Strong WiFi Password"

    elif score >= 3:
        return "Medium WiFi Password"

    else:
        return "Weak WiFi Password"

# User Input
wifi_password = input("Enter WiFi Password: ")

# Check Password Strength
result = check_wifi_password(wifi_password)

# Print Result
print("\nWiFi Password Security Status:", result)

# Save Output
with open("output.txt", "w") as file:
    file.write(f"WiFi Password Security Status: {result}")