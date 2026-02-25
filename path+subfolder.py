import os

base_location = r"C:\Users\SkandhanSivagnanam\Desktop\test_folder"

subfolders = ["subfolder1" ,"subfolder2", "subfolder3"]

for folder in subfolders:
    full_path =  os.path.join(base_location, folder)
    os.makedirs(full_path, exist_ok=True)

print("Folders created successfully!")
