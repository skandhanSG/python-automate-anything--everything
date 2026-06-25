with open("sample.txt", "w") as file:
    file.write("Hello Skandha")

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

with open("sample.txt", "a") as file:
    file.write( "\n how are you")    

with open("sample.txt", "r") as file:
    cont = file.read()
    print(cont)
