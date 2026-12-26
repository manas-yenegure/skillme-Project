import os
import shutil

from monitor import folder_size, human_size, largest_files


class Check:
    """Base class: every check has a name and a run() method."""

    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError("Each check must define run()")

    def result(self, status, detail):
        return {"name": self.name, "status": status, "detail": detail}


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__(f"Disk space ({path})")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        try:
            usage = shutil.disk_usage(self.path)
        except OSError as error:
            return self.result("FAIL", f"Cannot read path: {error}")

        free = usage.free / usage.total * 100
        if free < self.min_free_percent:
            status = "FAIL"
        elif free < self.min_free_percent + 10:  # close to the limit
            status = "WARN"
        else:
            status = "OK"
        return self.result(status, f"{free:.1f}% free (minimum {self.min_free_percent}%)")


class FolderSizeCheck(Check):
    def __init__(self, path, max_folder_mb):
        super().__init__(f"Folder size ({path})")
        self.path = path
        self.max_bytes = max_folder_mb * 1024 * 1024

    def run(self):
        if not os.path.isdir(self.path):
            return self.result("FAIL", "Folder does not exist")

        size = folder_size(self.path)
        if size > self.max_bytes:
            status = "FAIL"
        elif size > self.max_bytes * 0.8:
            status = "WARN"
        else:
            status = "OK"
        return self.result(status, f"{human_size(size)} (limit {human_size(self.max_bytes)})")


class LargeFileCheck(Check):
    def __init__(self, path, max_file_mb):
        super().__init__(f"Largest file ({path})")
        self.path = path
        self.max_bytes = max_file_mb * 1024 * 1024

    def run(self):
        if not os.path.isdir(self.path):
            return self.result("FAIL", "Folder does not exist")

        files = largest_files(self.path, 1)
        if not files:
            return self.result("OK", "No files found")

        size, filepath = files[0]
        status = "WARN" if size > self.max_bytes else "OK"
        return self.result(status, f"{os.path.basename(filepath)} is {human_size(size)}")
