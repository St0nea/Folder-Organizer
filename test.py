from pathlib import Path
import sys
from collections import defaultdict
import shutil
from datetime import datetime

DOWNLOADS = Path.home() / "Downloads"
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
    ".gif": "Images",
    ".webp": "Images",
    ".bmp": "Images",
    ".svg": "Images",
    ".heic": "Images",
    ".docx": "Docs",
    ".doc": "Docs",
    ".odt": "Docs",
    ".rtf": "Docs",
    ".odp": "Presentations",
    ".ppt": "Presentations",
    ".pptx": "Presentations",
    ".xlsx": "Excel",
    ".xls": "Excel",
    ".csv": "Excel",
    ".ods": "Excel",
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".flac": "Audio",
    ".m4a": "Audio",
    ".ogg": "Audio",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".wmv": "Videos",
    ".webm": "Videos",
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".json": "Code",
    ".xml": "Code",
    ".exe": "Installers",
    ".bat": "Installers",
    ".msi": "Installers",
    ".apk": "Installers",
    ".epub": "eBooks",
    ".txt" : "Notepad"
}

filesToOrganize = []

CREATE_ANS = ("y", "n")
DENIED_CHARS = ('"', '/', '\\', ':', '*', '?', '<', '>', '|')
SORT_BY = ("name", "date", "size")

def dateFormat(timestamp):
    """Takes the date of each file formats and returns it in a human-readable format."""
    getDate = datetime.fromtimestamp(timestamp)
    formattedDate = getDate.strftime("%Y-%m-%d %H:%M:%S")
    return formattedDate

def sizeFormat(size):
    """Format the size in bytes to a human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"

def askYesNo(question):
    """Ask a yes/no question and return the answer."""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer not in CREATE_ANS:
            print("Invalid answer, please try again")
        if answer == "y":
            return True
        if answer == "n": 
            return False

#FILE
def scanFiles():
    """Scan the Downloads folder and group files by their type."""
    groups = defaultdict(list)
    for file in DOWNLOADS.iterdir():
        if file.is_file() and file.suffix.lower() in fileType:
            groups[fileType[file.suffix.lower()]].append(file)
            print(groups)
            # print(sorted("This is a test string from Andrew".split(), key=str.casefold))
    if SORT_BY == "name":
        sortKey = lambda f: f.name.casefold()
    elif SORT_BY == "date":
        sortKey = lambda f: f.stat().st_mtime
    elif SORT_BY == "size":
        sortKey = lambda f: f.stat().st_size
    else:
        sortKey = lambda f: f.name.casefold()
    for heading, files in groups.items():
        groups[heading] = sorted(files, key=sortKey)
    return groups

def displayFiles(groups):
    """Display the grouped files in a numbered list format."""
    flat = []
    num = 1

    for group, files in groups.items():
        print(f"{group.upper()}:")
        for file in files:
            fileStat = file.stat()
            fileDate = dateFormat(fileStat.st_mtime)
            fileSize = sizeFormat(fileStat.st_size)
            print(f"    {num}) {file.name}  {fileDate}  {fileSize}")
            flat.append(file)
            num += 1
        print()
    return flat

def chooseFile(files):
    """Prompt the user to choose a file from the displayed list."""
    while True:
        choice = input("Choose a file number OR type 'all' to select all (q to quit): ").strip().lower()
        if choice == "q":
            sys.exit(0)

        if choice == "all":
            return files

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
    """Scan the predefined folder types and return a dictionary of folder types and their subfolders."""
    # folderTypeList = sorted(f for f in documents.iterdir() if f.is_dir() and not Path.is_junction(f))  #can also do: f.is_junction()
    folderTypeList = {}
    for group, typeFolder in folderType.items():   #The inner loop runs completely, start to finish, every time the outer loop goes around once.
        if not typeFolder.exists():
            continue
        subfolders = sorted(f for f in typeFolder.iterdir() if f.is_dir() and not Path.is_junction(f))
        folderTypeList[group] = subfolders
    return folderTypeList

def displayFolderType(folderTypeList):
    """Display the folder types and their subfolders in a numbered list format."""
    folNum = 1
    folderFlat = []
    for folderRoot, folderName in folderTypeList.items():
        print(f"{folNum}) {folderRoot}")
        folderFlat.append(folderType[folderRoot])   #return the value of the key (folderRoot is the key in folderType)
        folNum += 1
        for subFol in folderName:
            print(f"    {folNum}|-> {subFol.name}")
            folderFlat.append(subFol)
            folNum += 1
    return folderFlat

def chooseFolder(folderFlat):
    """Prompt the user to choose a folder from the displayed list."""
    while True:
            choice = input("Choose a folder number (b to go back OR q to quit): ").strip().lower()
            if choice == "q":
                sys.exit(0)
            if choice == "b":
                return None
            if choice.isdigit() and 1 <= int(choice) <= len(folderFlat): 
                chosenFolder = folderFlat[int(choice) - 1]
                if askYesNo(f"Move to this folder: {chosenFolder.name}? ({chosenFolder.parent.name})"): 
                    return chosenFolder
                continue
                # chosenFolder = input("Move to this folder? y/n: ").strip().lower()
                # if chosenFolder == "n":
                #     continue
                # if chosenFolder == "y":
                #     chosenFolder = folderFlat[int(choice) - 1] 
                #     print(f"File was moved into: {chosenFolder.name}.")
                #     return folderFlat[int(choice) - 1] 
            print("Invalid choice, try again")

def createDir(folderFlat):
        """Prompt the user to create a new directory in one of the displayed folders."""
        if askYesNo("Do you want to create a new directory?"):
            while True:
                createPath = input("Where do you want to create the directory? (Enter the folder number) (Enter to cancel): ").strip().lower()
                if not createPath:
                    print("Creation cancelled.")
                    return None
                if createPath.isdigit() and 1 <= int(createPath) <= len(folderFlat):
                    chosenFolder = folderFlat[int(createPath) - 1]
                    while True:
                        createdDir = input("Name of the directory (Press Enter to cancel): ").strip().rstrip(".")
                        if not createdDir:
                            print("Creation cancelled.")
                            return None
                        if any(char in createdDir for char in DENIED_CHARS):
                            print(f"Directory name cannot contain the following characters: {' '.join(DENIED_CHARS)}. Please try again.")
                            continue
                        dirPath = chosenFolder / createdDir
                        if dirPath.exists():
                            print(f"Directory '{dirPath}' already exists. Please try again.")
                            continue
                        dirPath.mkdir()
                        print(f"Created directory: {dirPath}")
                        return dirPath
                else:
                    print("Invalid folder number. Please try again.")  

def moveFile(selected, target):
    """Move the selected files to the target folder, handling any errors or skipped files."""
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
        except OSError as e:
            caughtError.append(e)
    
    return skippedFiles, movedFiles, caughtError

#MAIN
def main():
    """Main function to orchestrate the file organization process."""
    while True: 
        scanFile = scanFiles()
        files = displayFiles(scanFile)
        if not files:
            print("nothing to organize")
            sys.exit(0)

        selected = chooseFile(files)

        scanFolder = scanFolderType()
        folderListDisplay = displayFolderType(scanFolder)
        
        # print(len(folderListDisplay))
        # print(folderListDisplay)

        createdDir = createDir(folderListDisplay)
        print(createdDir)

        if createdDir is None:
            target = chooseFolder(folderListDisplay)
        else:
            target = createdDir
            # print(f"File was moved into: {target.name}.")

        if target is None:
            continue

        skippedFiles, movedFiles, caughtError = moveFile(selected, target)
        
        for mFile in movedFiles:
            print(f"Moved file: {mFile}")

        for sFile in skippedFiles:
            print(f"Files skipped: {sFile}")

        for errors in caughtError:  #NEEDS TO BE TESTED
            print(f"ERRORS: {errors}\n")

        print("------------------------")
        print(f"Total files moved: {len(movedFiles)}")
        print("------------------------")
        print(f"Total files skipped: {len(skippedFiles)}")
        print("------------------------")
        print(f"Total errors: {len(caughtError)}")
        print("------------------------")
        
        # while True:
        #     moveMoreFiles = input("Do you want to move more files? y/n: ").strip().lower()
        #     moveMoreAns = ("y", "n")
        #     if moveMoreFiles not in moveMoreAns:
        #         print("Invalid answer, try again")
        #     else:
        #         break
        # if moveMoreFiles == "y":
        #     continue
        # if moveMoreFiles == "n":
        #     remainingFiles = scanFiles()
        #     if len(remainingFiles) >= 1:
        #         print("Files still in Downloads:\n")
        #         displayFiles(remainingFiles)
        #     else:
        #         print("Nothing left in Downloads!")
        #     break
        if not askYesNo("Do you want to move more files?"):
            remainingFiles = scanFiles()
            if len(remainingFiles) >= 1:
                print("Files still in Downloads:\n")
                displayFiles(remainingFiles)
            else:
                print("Nothing left in Downloads!")
            break
        

if __name__ == "__main__":
    main()
    # scanFiles()
    # displayFiles(scanFiles())
    # print(sizeFormat(size=1500000))
    # scanFiles()
