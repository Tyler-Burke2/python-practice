import os
import shutil
import time
import datetime

DOWNLOADS_FOLDER = os.path.expanduser("~/Downloads")
AGE_LIMIT = 72

# True = test
# False = run the program for real \/\/
DRY_RUN = False

log = open("sorter_log.txt", "a")

# Main loop
for filename in os.listdir(DOWNLOADS_FOLDER):
    if os.path.isdir(os.path.join(DOWNLOADS_FOLDER, filename)):
           continue
    elif filename.startswith("."):
           continue
    elif filename.endswith(".crdownload") or filename.endswith(".part"):
           continue
    file_path = os.path.join(DOWNLOADS_FOLDER, filename)
    age = (time.time() - os.path.getmtime(file_path)) / 3600
    if age < AGE_LIMIT:
           continue
    print(filename)
    name, extension = os.path.splitext(filename)
    extension = extension.lower()
    print(extension)
    if extension in [".png", ".jpg", ".jpeg", ".heic", ".gif"]:
        if DRY_RUN == True:
            print(f"Would move {filename} to Pictures")
        else:
            os.makedirs(f"{DOWNLOADS_FOLDER}/Pictures", exist_ok=True)
            destination = os.path.join(DOWNLOADS_FOLDER, "Pictures", filename)
            counter = 1
            while os.path.exists(destination):
                new_name = f"{name}_{counter}{extension}"
                destination = os.path.join(DOWNLOADS_FOLDER, "Pictures", new_name)
                counter += 1
            shutil.move(file_path, destination)
            log.write(f"{datetime.datetime.now()} - Moved {filename} to Pictures\n")
    elif extension in [".pdf", ".doc", ".docx", ".txt", ".rtf", ".md", ".pptx"]:
        if DRY_RUN == True:
            print(f"Would move {filename} to Documents")
        else:
            os.makedirs(f"{DOWNLOADS_FOLDER}/Documents", exist_ok=True)
            destination = os.path.join(DOWNLOADS_FOLDER, "Documents", filename)
            counter = 1
            while os.path.exists(destination):
                new_name = f"{name}_{counter}{extension}"
                destination = os.path.join(DOWNLOADS_FOLDER, "Documents", new_name)
                counter += 1
            shutil.move(file_path, destination)
            log.write(f"{datetime.datetime.now()} - Moved {filename} to Documents\n")
    elif extension in [".mp4", ".mov", ".m4v"]:
        if DRY_RUN == True:
            print(f"Would move {filename} to Videos")
        else:   
            os.makedirs(f"{DOWNLOADS_FOLDER}/Videos", exist_ok=True)
            destination = os.path.join(DOWNLOADS_FOLDER, "Videos", filename)
            counter = 1
            while os.path.exists(destination):
                new_name = f"{name}_{counter}{extension}"
                destination = os.path.join(DOWNLOADS_FOLDER, "Videos", new_name)
                counter += 1
            shutil.move(file_path, destination)
            log.write(f"{datetime.datetime.now()} - Moved {filename} to Videos\n")
    else:
        if DRY_RUN == True:
            print(f"Would move {filename} to Other")
        else:   
            os.makedirs(f"{DOWNLOADS_FOLDER}/Other", exist_ok=True)
            destination = os.path.join(DOWNLOADS_FOLDER, "Other", filename)
            counter = 1
            while os.path.exists(destination):
                new_name = f"{name}_{counter}{extension}"
                destination = os.path.join(DOWNLOADS_FOLDER, "Other", new_name)
                counter += 1
            shutil.move(file_path, destination)
            log.write(f"{datetime.datetime.now()} - Moved {filename} to Other\n")

log.close()