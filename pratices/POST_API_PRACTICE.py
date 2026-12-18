import requests

url = "https://jsonplaceholder.typicode.com/users"

data = {
    "name": "Sriram",
    "username": "sriram",
    "email": "sriram@example.com"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())