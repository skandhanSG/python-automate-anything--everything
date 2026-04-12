import requests

response = requests.get("https://api.github.com")

data = response.json()

print(data)
print("\n")
print(data["current_user_url"])