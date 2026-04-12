import requests
import csv

url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url,timeout=5)
    

    if response.status_code == 200:
        data = response.json()

        with open("values.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name","Email"])# header
            
            for user in data:
                writer.writerow([user["name"],user["email"]])
                
        try:
            with open("values.csv","r") as file:
                content = csv.reader(file)

                for row in content:
                    print(row)
        except FileNotFoundError:
            print("file not found")
        except Exception as e:
            print("error : ",e)        

        print("values uploaded properly")        

    else :
        print("no proper response we got status code :",response.status_code)
        
except requests.exceptions.Timeout:
    print("request time out")
except requests.exceptions.RequestException as e:
    print("error : ",e)                          