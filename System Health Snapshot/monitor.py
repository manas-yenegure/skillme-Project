import os
import shutil
from datetime import datetime


# Disk space in GB
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    gb = 1024 * 1024 * 1024
    return total / gb, used / gb, free / gb


# list of (size, filepath) for every file in the folder
def get_files(path):
    files_list = []
    for root, folders, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root,name)
            try:
                size = os.path.getsize(filepath)
                files_list.append((size,filepath))
            except OSError:
                pass  
    return files_list


# Total size of the folder
def folder_size(path):
    total = 0
    for size, filepath in get_files(path):
        total = total + size
    return total


# The n biggest files
def largest_files(path, n):
    files_list = get_files(path)
    files_list.sort(reverse=True)
    return files_list[:n]


# Bytes to readable text
def human_size(num_bytes):
    if num_bytes < 1024:
        return f"{num_bytes} B"
    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"
    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / 1024 ** 2:.1f} MB"
    else:
        return f"{num_bytes / 1024 ** 3:.1f} GB"


# Main program
def main():
    folder = input("Folder to scan (press Enter for current folder): ")
    folder = folder.strip().strip('"')
    if folder == "":
        folder = "."

    if not os.path.isdir(folder):
        print("Sorry, that folder does not exist.")
        return

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total, used, free = disk_usage(folder)
    free_percent = free / total * 100
    size = human_size(folder_size(folder))

    print("----- SYSTEM HEALTH REPORT -----")
    print("Time:", time)
    print(f"Disk total: {total:.1f} GB")
    print(f"Disk used: {used:.1f} GB")
    print(f"Disk free: {free:.1f} GB")
    print("Folder size:", size)

    print("Top 5 largest files:")
    for file_size, filepath in largest_files(folder, 5):
        print(human_size(file_size), "-", filepath)

    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(f"{time} | free disk: {free_percent:.1f}% | folder size: {size}\n")


if __name__ == "__main__":
    main()