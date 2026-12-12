
from pathlib import Path
import hashlib
import tkinter as tk
from tkinter import filedialog
import os
import json



def reading():
   
    name = input("Enter a file path (including extension) or a folder path: ").strip().strip('"')
    file_path = Path(name).expanduser()

    if file_path.is_dir():
        
        content = os.listdir(file_path)
        

        if content:
                print(content)
        else:
                print(f"{file_path} is empty.")
        return file_path

    elif file_path.is_file():
        with file_path.open("r") as file:
            content = file.read()

        if content:
            print(content)
        else:
            print(f"{file_path} is empty.")

        return file_path

    else:
        print(f"File not found: {file_path}")
        return None


def calculate_hash(file_path):
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(65536)

            if not data:
                break

            sha256_hash.update(data)

    return sha256_hash.hexdigest()



def get_snapshot(file_path):
    snapshot = {}

    for entry in file_path.rglob("*"):
            if entry.is_dir():
                snapshot[str(entry)] = entry.stat().st_mtime
    return snapshot
          
    
                

json_file = Path(r"\\Users\\lovre\\Desktop\\filemonitor")


def check_offline_changes(file_path, state_file="state.json", log_file="Log.json"):
    secret = 'BORUT_JE_KULL'
    try:
        with open(state_file, "r") as f:
            previous = json.load(f)
            
        change_log = []
        with open(log_file, "r") as f2:
            change_log = json.load(f2)

        current = get_snapshot(file_path)
        

        for fileName, mtime in current.items():
            if fileName not in previous:
                print(f"Added while offline: {fileName}")
                change_log.append({
                                     "Type": "Added",
                                     "File":  fileName,
                                     "Date": mtime
                                    
                                                })
            elif mtime != previous[fileName]:
                print(f"Modified while offline: {fileName}")
                change_log.append({
                                    "Type": "Modified",
                                    "File":  fileName,
                                    "Date": mtime
                                    
                                })
        for fileName, mtime in previous.items():
            if fileName not in current:
                print(f"Deleted file: {fileName}")
                change_log.append({
                                   "Type": "Deleted",
                                   "File":  fileName,
                                   "Date": mtime
                                   
                               })
       
        with open(state_file, "w") as f:
           json.dump(current, f, indent=2)

    
           
        with open(log_file, "w") as f2:
            json.dump(change_log, f2, indent=2)

    except FileNotFoundError:
        print("No previous snapshots found. Creating initial snapshot.")

        current = get_snapshot(file_path)

        

    



def check_hash(file_path, new_result):
    savedFile = Path(r"C:\\Users\\lovre\\Desktop\\filemonitor\\Hashes.txt")
    hashes ={}
    with open(savedFile, "r") as file:
        for line in file:
            path, stored_hash = line.strip().split("|")
            hashes[path] = stored_hash
    

    print(hashes)

    if str(file_path) in hashes:
        old_result = hashes[str(file_path)]

        print("Old hash:", old_result)
        print("New hash:", new_result)
        print("Comparing hashes...")

        if new_result == old_result:
            print("The file has not been modified!")
        else:
            print("The file was modified!")
            hashes[str(file_path)] = new_result

            with open(savedFile, "w") as file:
                for path, stored_hash in hashes.items():
                    file.write(path + "|" + stored_hash + "\n")

    else:
      hashes[str(file_path)] = new_result
      with open(savedFile, 'w') as file:
          for path, stored_hash in hashes.items():
              file.write(path + "|" + stored_hash + "\n")
      print("Initial hash saved!")

    

file_path = reading()

if file_path is not None:

    if file_path.is_file():
        new_result = calculate_hash(file_path)
        check_hash(file_path, new_result)

    elif file_path.is_dir():
        for item in file_path.rglob("*"):
            if item.is_file():
                new_result = calculate_hash(item)
                check_hash(item, new_result)
            
        check_offline_changes(file_path)






##with open(r"C:\\Users\\lovre\\Desktop\\filemonitor\\Hashes.txt", 'a') as file:
  ##  file.write((str(file_path) + "|" + new_result) + "\n")


    


#\Users\lovre\Desktop\test.txt