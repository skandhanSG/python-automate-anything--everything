import requests

url = "https://httpbin.org/post"

info ={
    "user_name": "skandhan",
    "password": "1234"
}

response = requests.post(url,json = info)

print (response.json())