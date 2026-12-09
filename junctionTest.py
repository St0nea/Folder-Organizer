from pathlib import Path
from collections import defaultdict
import sys

downloads = Path.home() / "Downloads"
documents = Path.home() / "Documents"
pictures = Path.home() / "Pictures"
videos = Path.home() / "Videos"
music = Path.home() / "Music"

folderGroup = {
    "Documents": Path.home() / "Documents",
    "Pictures": Path.home() / "Pictures",
    "Videos": Path.home() / "Videos",
    "Music": Path.home() / "Music"
}


# for i in documents.iterdir():
#     print(f"Folder: {i.name}")
#     print(Path.is_junction(i))

# for num, folderType in enumerate(folderGroup, start=1):
#     print(f"{num}) {folderType}")

# def scanFolder():
#     fileTypeList = {}
#     for group, folderType in folderGroup.items():   #The inner loop runs completely, start to finish, every time the outer loop goes around once.
#         print(f"{group}")
#         if not folderType.exists():
#             continue
#         subfolders = sorted(f for f in folderType.iterdir() if f.is_dir() and not Path.is_junction(f))
#         for sub in subfolders:
#             print(f"|-> {sub.name}")
#         fileTypeList[group] = subfolders
#     return fileTypeList



# def createDir():
#     createdDir = input("Name of the directory: ").strip()
#     dirPath = Path.home() / "Documents" / createdDir
#     dirPath.mkdir(mode=0o777, parents=False, exist_ok=False)
#     print(f"Created directory: {dirPath}")

folNum = 1
testFolderFlat = []
for group, typeFolder in folderGroup.items():
    testDir = {}
    folder = sorted(f for f in typeFolder.iterdir() if f.is_dir() and not Path.is_junction(f))
    testDir[group] = folder
    # print(testDir)
    for folderRoot, folderName in testDir.items():
        print(f"{folNum}) {folderRoot}")
        testFolderFlat.append(folderGroup[folderRoot])   #return the value of the key (folderRoot is the key in folderType)
        folNum += 1


choice = input("Choose a folder number (q to quit): ").strip().lower()
if choice == "q":
    sys.exit(0)
if choice.isdigit() and 1 <= int(choice) <= len(testFolderFlat):
    chosenFolder = testFolderFlat[int(choice) - 1]
    print(chosenFolder.name)

createdDir = input("Name of the directory: ").strip()
dirPath = Path.home() / chosenFolder / createdDir
dirPath.mkdir(mode=0o777, parents=False, exist_ok=False)
print(f"Created directory: {dirPath}")
    # for name, path in folder.items():
    #     print(f"{name}: {path}")
    #     for folName in path:
    #         print(f"{folName.name}")

# if __name__ == "__main__":
    # createDir()