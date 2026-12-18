# Folder Organizer

A small command-line tool that tidies up your **Downloads** folder. It lists the files in Downloads grouped by type, lets you pick which ones to move, and moves them into a folder you choose in **Documents**, **Pictures**, **Videos** or **Music**. You can also create a new folder on the spot.

Built in Python as a learning project.

## Features

- **Grouped file list:** files in Downloads are shown under headings by type (images, documents, spreadsheets, archives, audio, video, installers and more), with one running number across all groups.
- **Flexible selection:** pick single files, several at once, ranges, or everything.
- **File details:** each file shows its size and last-modified date, and each group is sorted by name, date or size.
- **Destination browser:** shows Documents, Pictures, Videos and Music together with their subfolders. Windows' old "My Music / My Pictures / My Videos" shortcuts are hidden.
- **Create a folder while you sort:** make a new folder inside any listed folder and move the files straight into it.
- **Safe moves:**
  - files that already exist in the destination are skipped, never overwritten
  - files that can't be moved (for example, open in another program) are reported instead of crashing the program
  - every folder choice is confirmed before anything moves
- **Summary after each round:** how many files were moved, skipped and failed.
- **Leftover overview:** when you quit, it shows which files are still in Downloads.

## Requirements

- Windows
- Python 3.12 or newer (the script uses `Path.is_junction()`)
- No extra packages, only the standard library

## How to run

Open a terminal in the project folder and run:

```
python folderOrganizer.py
```

If `python` isn't recognized, try `py folderOrganizer.py`.

## How to use it

### 1. Choose files

The script shows the files in Downloads, grouped by type. At the prompt you can type:

| Input | What it does |
|---|---|
| `3` | selects file 3 |
| `1 4 7` | selects several files (separate with spaces) |
| `2-5` | selects a range, files 2 to 5 |
| `1 3-5 8` | mix of single numbers and ranges |
| `all` | selects every listed file |
| `q` | quits the program |

Invalid input (letters, numbers outside the list, reversed ranges like `5-2`) is rejected and you're asked again.

### 2. Create a new folder (optional)

You're asked whether you want to create a new folder.

- Answer `y`, choose the parent folder by its number, then type a name.
- Names that are empty, already exist, or contain characters Windows doesn't allow (`" / \ : * ? < > |`) are rejected.
- Press **Enter** at the folder-number or name prompt to cancel.
- Answer `n` to pick an existing folder instead.

### 3. Choose a destination

The destination list looks like this:

```
1) Documents
    2|-> Projects
    3|-> School
4) Pictures
    5|-> Screenshots
```

Type a number to choose a folder, then confirm with `y`. You can also type:

| Input | What it does |
|---|---|
| `b` | goes back to the file selection |
| `q` | quits the program |

Answering `n` at the confirmation lets you pick a different folder.

### 4. Move more files or quit

After the move you get a summary, then you're asked whether to move more files. Answer `n` to quit. The script then shows which files are still in Downloads.

## Customizing

The settings are at the top of the script:

- **`FILE_TYPE`** maps file extensions to group names. To recognize a new type, add an entry such as `".iso": "Archives"`. Extensions must be lowercase and include the dot. Files with extensions that aren't listed are ignored.
- **`FOLDER_TYPE`** lists the root folders shown as destinations. Add an entry to include another folder, for example your Desktop.
- **`SORT_BY`** sets the order of the files inside each group: `"name"`, `"date"` or `"size"`. Any other value falls back to name.

## Roadmap

Ideas planned for future versions:

- newest/largest first when sorting by date or size (reverse order)
- select a whole group at once (e.g. all PDFs)
- rename duplicates instead of skipping them
- dry run mode, a log of all moves, and undo
- a JSON settings file and auto-sort rules per file type
- a double-click launcher, background "watch" mode, and an `.exe` build
- a graphical window (tkinter)