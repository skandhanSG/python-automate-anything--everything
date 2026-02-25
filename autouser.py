from pathlib import Path

desktop = Path.home() / "Desktop"

new_folder = desktop / "NewFolder1" / "NewFolder2"

new_folder.mkdir(parents=True,  exist_ok=True)

print("folders created successfully!")