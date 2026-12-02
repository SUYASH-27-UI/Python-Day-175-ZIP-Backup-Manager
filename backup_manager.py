import os
import zipfile
from datetime import datetime

source_folder = input("Enter folder path to backup: ")

if not os.path.isdir(source_folder):
    print("Invalid folder path!")
    exit()

backup_folder = "backups"
os.makedirs(backup_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

zip_name = f"backup_{timestamp}.zip"
zip_path = os.path.join(backup_folder, zip_name)

file_count = 0

try:
    with zipfile.ZipFile(
        zip_path, "w", zipfile.ZIP_DEFLATED
    ) as backup:

        for root, dirs, files in os.walk(source_folder):

            for file in files:
                full_path = os.path.join(root, file)

                relative_path = os.path.relpath(
                    full_path, source_folder
                )

                backup.write(full_path, relative_path)
                file_count += 1

    print("\nBackup completed successfully!")
    print("Backup file:", zip_path)
    print("Files backed up:", file_count)

except OSError as error:
    print("Backup failed:", error)
    if os.path.exists(zip_path):
        os.remove(zip_path)
