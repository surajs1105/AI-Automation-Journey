
from pathlib import Path

# Create a main folder
main_folder = Path("Automation_Practice")

# Create subfolders
folders = ["Documents", "Images", "Videos", "Reports"]

main_folder.mkdir(exist_ok=True)

for folder in folders:
    folder_path = main_folder / folder
    folder_path.mkdir(exist_ok=True)
    print(f"Created: {folder}")

print("Automation completed!")
