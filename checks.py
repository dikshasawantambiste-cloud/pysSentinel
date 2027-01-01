import shutil
import os


class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed successfully"
        }


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        try:
            total, used, free = shutil.disk_usage(self.path)
            free_percent = (free / total) * 100

            if self.min_free_percent < 0 or self.min_free_percent > 100:
                status = "FAIL"
                detail = "Invalid threshold value"
            elif free_percent < self.min_free_percent:
                status = "WARN"
                detail = f"Free space is {free_percent:.2f}%"
            else:
                status = "OK"
                detail = f"Free space is {free_percent:.2f}%"

            return {
                "name": self.name,
                "status": status,
                "detail": detail
            }

        except Exception as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }
class FolderSizeCheck(Check):
    def __init__(self, path, max_folder_mb):
        super().__init__("Folder Size")
        self.path = path
        self.max_folder_mb = max_folder_mb

    def run(self):
        try:
            total_size = 0

            for root, dirs, files in os.walk(self.path):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        total_size += os.path.getsize(file_path)
                    except OSError:
                        continue

            size_mb = total_size / (1024 * 1024)

            if self.max_folder_mb < 0:
                status = "FAIL"
            elif size_mb > self.max_folder_mb:
                status = "WARN"
            else:
                status = "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Folder size is {size_mb:.2f} MB"
            }

        except Exception as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }


class LargeFileCheck(Check):
    def __init__(self, path, max_file_mb=100):
        super().__init__("Large File")
        self.path = path
        self.max_file_mb = max_file_mb

    def run(self):
        try:
            large_files = []

            for root, dirs, files in os.walk(self.path):
                for file in files:
                    file_path = os.path.join(root, file)

                    try:
                        size_mb = os.path.getsize(file_path) / (1024 * 1024)

                        if size_mb > self.max_file_mb:
                            large_files.append(file)

                    except OSError:
                        continue

            if self.max_file_mb < 0:
                status = "FAIL"
                detail = "Invalid file size threshold"
            elif large_files:
                status = "WARN"
                detail = f"Large files found: {len(large_files)}"
            else:
                status = "OK"
                detail = "No large files found"

            return {
                "name": self.name,
                "status": status,
                "detail": detail
            }

        except Exception as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }