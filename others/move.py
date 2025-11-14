import shutil
from datetime import datetime
import os
def move_files(src_folder1, src_folder2, dest_folder):
            now = datetime.now()
            day_no = now.strftime("%j") 
            week_no = now.strftime("%U") 
            year = now.strftime("%Y")
            new_folder_name = f"day_{day_no}_week_{week_no}_year_{year}"
            new_dest_folder = os.path.join(dest_folder, new_folder_name)
            if not os.path.exists(new_dest_folder):
                os.makedirs(new_dest_folder)
            for filename in os.listdir(src_folder1):
                src_path = os.path.join(src_folder1, filename)
                if os.path.isfile(src_path):
                    shutil.move(src_path, os.path.join(new_dest_folder, filename))
                    print(f"Moved: {src_path} to {new_dest_folder}")
            for filename in os.listdir(src_folder2):
                src_path = os.path.join(src_folder2, filename)
                if os.path.isfile(src_path):
                    shutil.move(src_path, os.path.join(new_dest_folder, filename))
                    print(f"Moved: {src_path} to {new_dest_folder}")
source_folder1 = r'D:\Supplyon\supplyon\from_supplyon'
source_folder2 = r'D:\Supplyon\zip'
destination_folder = r'D:\Supplyon\supplyon\supplyon'
move_files(source_folder1, source_folder2, destination_folder)