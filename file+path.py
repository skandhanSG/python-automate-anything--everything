import os

path = r"C:\Users\SkandhanSivagnanam\Desktop\test_folder\subfolder"

os.makedirs(path, exist_ok=True)

print("Folder created successfully")