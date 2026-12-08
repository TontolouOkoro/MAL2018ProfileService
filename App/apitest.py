import requests
api_Url = "https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users"

email = input("Email: ")
password = input("Password: ")

try:
    response = requests.post(
        api_Url,
        json={"email": email, "password": password},
        timeout=10
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

except requests.exceptions.RequestException as error:
    print(error)