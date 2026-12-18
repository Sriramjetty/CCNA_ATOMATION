import requests

url = "https://jsonplaceholder.typicode.com/users/1"

data = {
    "id": 1,
    "name": "Sriram Jetty",
    "username": "sriram",
    "email": "sriram@example.com"
}

response = requests.put(url, json=data)

print("Status Code:", response.status_code)
print("Updated Data:", response.json())