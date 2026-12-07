# Problem statement: Fetch user details from an API
# Develop a Python program that connects to a public API, fetches user details, and displays the following information:
# User ID
# Name
# Username
# Email
# City
# API: JSONPlaceholder – a free fake REST API for practice.

# API endpoint: https://jsonplaceholder.typicode.com/users/1
import requests

# API URL
url = "https://jsonplaceholder.typicode.com/users/1"

try:
    # Send GET request
    response = requests.get(url, timeout=10)

    # Check response status
    response.raise_for_status()

    # Convert JSON response into Python dictionary
    user = response.json()

    # Display user details
    print("----- USER DETAILS -----")

    print("User ID   :", user["id"])
    print("Name      :", user["name"])
    print("Username  :", user["username"])
    print("Email     :", user["email"])
    print("City      :", user["address"]["city"])

    print("\nSuccessfully fetched user details from API!")

except requests.exceptions.RequestException as error:
    print("API Error:", error)
