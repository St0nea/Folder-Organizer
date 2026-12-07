from pathlib import Path
from collections import defaultdict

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

def scanFolder():
    fileTypeList = {}
    for group, folderType in folderGroup.items():   #The inner loop runs completely, start to finish, every time the outer loop goes around once.
        print(f"{group}")
        if not folderType.exists():
            continue
        subfolders = sorted(f for f in folderType.iterdir() if f.is_dir() and not Path.is_junction(f))
        for sub in subfolders:
            print(f"|-> {sub.name}")
        fileTypeList[group] = subfolders
    return fileTypeList


if __name__ == "__main__":
    scanFolder()