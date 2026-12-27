import shutil

total, used, free = shutil.disk_usage("/")
print(f"Disk used: {used / total * 100:.1f}%")
