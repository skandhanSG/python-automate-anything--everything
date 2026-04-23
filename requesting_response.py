import requests

try:
    response = requests.get("https://api.github.com")
    response.raise_for_status
    print(response.json())
    data = response.json()
    print(data["current_user_url"])

except requests.exceptions.RequestException as e:   
    print("error :",e)