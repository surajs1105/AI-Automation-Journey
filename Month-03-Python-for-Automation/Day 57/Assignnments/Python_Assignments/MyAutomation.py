from pathlib import Path

# Create a main folder
main_folder = Path("My Automation")

# Create a subfolders
folders = ["Python", "Java", "Projects", "Notes", "Assignment"]

main_folder.mkdir(exist_ok=True)

for folder in folders:
    folder_path = main_folder / folder
    folder_path.mkdir(exist_ok=True)
    print(f"Created: {folder}")

print("Automation Completed !")    