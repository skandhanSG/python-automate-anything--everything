from pathlib import Path

desktop = Path.home() / "Desktop"

base_folder = desktop / "test_folder"

folders = ["subfolder21" , "subfolder22"]

for fold in folders:
    if (base_folder / fold).exists():
        print(f"{fold} already exists!")
    
    else:
        (base_folder / fold).mkdir(parents=True, exist_ok=True)
        print("Folders created successfully!")

