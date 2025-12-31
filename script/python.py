import os
import shutil

# Ask user for the folder path to organize
folder_path = input("/root/file_automation/automate")

# Define file categories and their extensions
file_categories = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".txt", ".pdf", ".docx"],
    "Videos": [".mp4", ".avi"],
    "Audio": [".mp3", ".wav"]
}

# List all files in the folder
files = os.listdir(folder_path)

# Loop through each file
for file in files:
    file_path = os.path.join(folder_path, file)
    
    # Skip folders
    if os.path.isdir(file_path):
        continue
    
    # Get the file extension
    file_ext = os.path.splitext(file)[1].lower()
    
    moved = False
    # Check which category the file belongs to
    for category, extensions in file_categories.items():
        if file_ext in extensions:
            category_path = os.path.join(folder_path, category)
            if not os.path.exists(category_path):
                os.makedirs(category_path)
            shutil.move(file_path, category_path)
            moved = True
            break
    
    # If file does not match any category, move to Others
    if not moved:
        others_path = os.path.join(folder_path, "Others")
        if not os.path.exists(others_path):
            os.makedirs(others_path)
        shutil.move(file_path, others_path)

print("Files organized successfully!")
