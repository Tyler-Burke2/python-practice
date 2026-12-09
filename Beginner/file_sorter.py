import os
import shutil

# FOLDER CREATION
folder = "sorter_test_folder"
if os.path.exists(folder):
    if "test" in folder:
        shutil.rmtree(folder)
os.makedirs(folder)

# FILE CREATION
with open("sorter_test_folder/readme.txt", "w") as file:
    file.write("hello")
with open("sorter_test_folder/journal_entry.txt", "w") as file:
    file.write("My journal. Day #1:")
with open("sorter_test_folder/exam_preparation.txt", "w") as file:
    file.write("Calculus, derivatives, integrals")
with open("sorter_test_folder/book_report.txt", "w") as file:
    file.write("How Big Things Get Done: Bent Flyvbjerg")
with open("sorter_test_folder/emails.txt", "w") as file:
    file.write("tylerburke891@gmail.com")
with open("sorter_test_folder/picture.jpg", "w") as file:
    file.write("hello")
with open("sorter_test_folder/picture0.png", "w") as file:
    file.write("hello")
with open("sorter_test_folder/picture1.pdf", "w") as file:
    file.write("hello")
with open("sorter_test_folder/word.doc", "w") as file:
    file.write("hello")
with open("sorter_test_folder/word0.xyz", "w") as file:
    file.write("hello")

decision = input("Would you like to sort the files? (Y/N)")
if decision == "Y":
    # SORTING ALGORITHM
    for filename in os.listdir(folder):
        print(filename)
        name, extension = os.path.splitext(filename)
        print(extension)
        if extension == ".txt":
            os.makedirs(f"{folder}/txt", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/txt/{filename}")
        elif extension == ".png":
            os.makedirs(f"{folder}/png", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/png/{filename}")
        elif extension == ".jpg":
            os.makedirs(f"{folder}/jpg", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/jpg/{filename}")
        elif extension == ".pdf":
            os.makedirs(f"{folder}/pdf", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/pdf/{filename}")
        elif extension == ".doc":
            os.makedirs(f"{folder}/doc", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/doc/{filename}")
        else:
            os.makedirs(f"{folder}/misc", exist_ok=True)
            shutil.move(f"{folder}/{filename}", f"{folder}/misc/{filename}")
else:
    print("Goodbye")