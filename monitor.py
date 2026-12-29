import os
import shutil
from datetime import datetime


# Convert bytes into KB, MB or GB
def human_size(size):
    if size >= 1024 ** 3:
        return str(round(size / (1024 ** 3), 2)) + " GB"
    elif size >= 1024 ** 2:
        return str(round(size / (1024 ** 2), 2)) + " MB"
    elif size >= 1024:
        return str(round(size / 1024, 2)) + " KB"
    else:
        return str(size) + " Bytes"


# Check disk usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return total, used, free


# Calculate folder size
def folder_size(folder):
    total_size = 0

    for root, dirs, files in os.walk(folder):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                pass

    return total_size


# Find 5 largest files
def largest_files(folder):
    file_list = []

    for root, dirs, files in os.walk(folder):
        for file in files:
            file_path = os.path.join(root, file)

            try:
                size = os.path.getsize(file_path)
                file_list.append((file, size))
            except OSError:
                pass

    file_list.sort(key=lambda x: x[1], reverse=True)

    return file_list[:5]


# Main program
def main():

    print("\n===== PYSENTINEL SYSTEM HEALTH REPORT =====")

    folder = input("\nEnter folder path (press Enter for current folder): ")

    if folder.strip() == "":
        folder = os.getcwd()

    if not os.path.isdir(folder):
        print("Invalid folder path! Please enter a valid folder.")
        return

    total, used, free = disk_usage(folder)

    size = folder_size(folder)

    big_files = largest_files(folder)

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print("\nDate and Time:", current_time)

    print("\n----- DISK INFORMATION -----")
    print("Total Space:", human_size(total))
    print("Used Space :", human_size(used))
    print("Free Space :", human_size(free))

    print("\n----- FOLDER INFORMATION -----")
    print("Folder:", folder)
    print("Folder Size:", human_size(size))

    print("\n----- TOP 5 LARGEST FILES -----")

    if big_files:
        for name, file_size in big_files:
            print(name, "-", human_size(file_size))
    else:
        print("No files found.")

    print("\n===== REPORT COMPLETED =====")

    log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "health_log.txt")

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(
            current_time
            + " | Folder: " + folder
            + " | Total: " + human_size(total)
            + " | Used: " + human_size(used)
            + " | Free: " + human_size(free)
            + " | Folder Size: " + human_size(size)
            + "\n"
        )

    print("\nHealth report saved in health_log.txt")


# Run program
if __name__ == "__main__":
    main()
