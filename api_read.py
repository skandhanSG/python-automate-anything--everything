import requests

response = requests.get("https://api.github.com/users/skandhansg")
data = response.json()

print(data)
with open("user.txt", "w") as file:
    file.write(str(data))

with open("user.txt", "r") as file:
    content = file.read()
    print(content)