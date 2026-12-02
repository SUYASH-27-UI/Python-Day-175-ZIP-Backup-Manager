# Python-Day-175-ZIP-Backup-Manager
# Python Day 175 – Automated ZIP Backup Manager

## Description
A Python utility that creates timestamp-based ZIP backups of folders and their contents.

## Features
- Accepts a source folder path
- Checks whether the folder exists
- Includes files from subfolders
- Compresses files into a ZIP archive
- Creates a backup directory automatically
- Generates unique timestamp-based filenames

## Files
- `backup_manager.py` – Main Python program
- `backups/` – Stores generated ZIP backups

## Run
```bash
python backup_manager.py
```

## Concepts Used
- os module
- zipfile module
- Directory traversal
- File handling
- Exception handling
- Date and time

## Note
The program creates a backup copy. It does not delete or modify the original files.
