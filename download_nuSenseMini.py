import kagglehub
import shutil
import os

# Download to cache first
cache_path = kagglehub.dataset_download("aadimator/nuscenes-mini")

# Destination folder inside your project
dest_path = os.path.join(os.getcwd(), "nuscenes-mini")

# Move dataset to project folder
if not os.path.exists(dest_path):
    shutil.move(cache_path, dest_path)

print("Dataset downloaded to:", dest_path)
