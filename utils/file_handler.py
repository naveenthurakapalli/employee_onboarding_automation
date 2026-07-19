import pandas as pd
import shutil
import os

def check_file_exists(file_path):
    return os.path.exists(file_path)

def read_csv_file(file_path):
    return pd.read_csv(file_path)

def archive_file(file_path):

    destination_folder = "archive"

    os.makedirs(destination_folder, exist_ok=True)

    shutil.move(file_path, destination_folder)