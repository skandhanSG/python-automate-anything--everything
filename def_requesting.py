import requests

def get_user(user):
    url = f"https://api.github.com/users/{user}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.HTTPError:
        return "user not found"
    
    except requests.exceptions.RequetsException:
        return "API call failed"
    
result = get_user("skandhan-")
print(result)