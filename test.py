from pathlib import Path
import sys
from collections import defaultdict
import shutil

downloads = Path.home() / "Downloads"
documents = Path.home() / "Documents"

folderType = {
    "Documents": Path.home() / "Documents",
    "Pictures": Path.home() / "Pictures",
    "Videos": Path.home() / "Videos",
    "Music": Path.home() / "Music"
}

fileType = {
    ".pdf": "PDFs",
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".docx": "Docs",
    ".doc": "Docs",
    ".pptx": "PPTX",
    ".txt" : "Notepad"
}

filesToOrganize = []

#FILE
def scanFiles():
    groups = defaultdict(list)
    for file in downloads.iterdir():
        if file.is_file() and file.suffix.lower() in fileType:
            groups[fileType[file.suffix.lower()]].append(file)
    
    return groups

def displayFiles(groups):
    flat = []
    num = 1

    for group, files in groups.items():
        print(f"{group.upper()}:")
        for file in files:
            print(f"    {num}) {file.name}")
            flat.append(file)
            num += 1
        print()
    return flat

def chooseFile(files):
    while True:
        choice = input("Choose a file number (q to quit): ").strip().lower()
        if choice == "q":
            sys.exit(0)

        parts = choice.split()
        multipleFiles = set()
        valid = True

        for part in parts:
            if "-" in part:
                numbers = part.split("-")
                if len(numbers) == 2:
                    if numbers[0].isdigit() and numbers[1].isdigit():
                        start = int(numbers[0])
                        end = int(numbers[1])
                        if 1 <= start <= end <= len(files):
                            multipleFiles.update(range(start, end + 1))
                        else:
                            print("Wrong input, please try again")
                            valid = False
                    else:
                        valid = False
                else:
                    valid = False
                
            else: 
                if part.isdigit() and 1 <= int(part) <= len(files):
                    multipleFiles.add(int(part))
                else:
                    valid = False
        if parts and valid and multipleFiles:
            return [files[i - 1] for i in multipleFiles]
        

#FOLDER
def scanFolderType():
    # fileTypeList = sorted(f for f in documents.iterdir() if f.is_dir() and not Path.is_junction(f))  #can also do: f.is_junction()
    fileTypeList = {}
    for group, typeFolder in folderType.items():   #The inner loop runs completely, start to finish, every time the outer loop goes around once.
        if not typeFolder.exists():
            continue
        subfolders = sorted(f for f in typeFolder.iterdir() if f.is_dir() and not Path.is_junction(f))
        fileTypeList[group] = subfolders
    return fileTypeList

def displayfileType(fileTypeList):
    folNum = 1
    folderFlat = []
    for folderRoot, folderName in fileTypeList.items():
        print(f"{folNum}) {folderRoot}")
        folNum += 1
        for subFol in folderName:
            print(f"    {folNum}|-> {subFol.name}")
            folderFlat.append(subFol)
            folNum += 1
    return folderFlat

    return fileTypeList

def chooseFolder(folderList):
    while True:
            choice = input("Choose a folder number (q to quit): ").strip().lower()
            if choice == "q":
                sys.exit(0)
            if choice.isdigit() and 1 <= int(choice) <= len(folderList):
                wrongFolder = input("Move to this folder? y/n: ").strip().lower()
                if wrongFolder == "n":
                    continue
                if wrongFolder == "y":
                    chosenFolder = folderList[int(choice) - 1] 
                    print(f"File was moved into: {chosenFolder.name}.")
                    return folderList[int(choice) - 1] 
            print("Invalid choice, try again")

def moveFile(selected, target):
    skippedFiles = []
    movedFiles = []
    caughtError = []
    
    for f in selected:
        destination = target / f.name
        if destination.exists():
            skippedFiles.append(f.name)
            continue
        try:
            shutil.move(str(f), str(destination))
            movedFiles.append(f.name)
        except EOFError as e:
            caughtError.append(e)
    
    return skippedFiles, movedFiles, caughtError

def createDir():
    ifCreate = input("Do you want to create a new directory? y/n: ").strip().lower()
    create = input("Name of the directory: ").strip()
    createAns = ("y", "n")
    if ifCreate not in createAns:
        print("Invalid answer, try again")
    else:
        sys.exit(0)

#MAIN
def main():
    while True: 
        scanFile = scanFiles()
        files = displayFiles(scanFile)
        if not files:
            print("nothing to organize")
            sys.exit(0)

        selected = chooseFile(files)

        scanFolder = scanFolderType()
        folderListDisplay = displayfileType(scanFolder)
        target = chooseFolder(folderListDisplay)

        skippedFiles, movedFiles, caughtError = moveFile(selected, target)
        
        for mFile in movedFiles:
            print(f"Moved file: {mFile}")

        for sFile in skippedFiles:
            print(f"Files skipped: {sFile}")

        for errors in caughtError:  #NEEDS TO BE TESTED
            print(f"ERRORS: {errors}\n")
        
        while True:
            moveMoreFiles = input("Do you want to move more files? y/n: ").strip().lower()
            moveMoreAns = ("y", "n")
            if moveMoreFiles not in moveMoreAns:
                print("Invalid answer, try again")
            else:
                break
        if moveMoreFiles == "y":
            continue
        if moveMoreFiles == "n":
            remainingFiles = scanFiles()
            if len(remainingFiles) >= 1:
                print("Files still in Downloads:\n")
                displayFiles(remainingFiles)
            else:
                print("Nothing left in Downloads!")
            break

if __name__ == "__main__":
    main()
