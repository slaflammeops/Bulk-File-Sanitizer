# -*- coding: utf-8 -*-
import os
import tkinter as tk
from tkinter import filedialog

def main():
    # Hide the main Tkinter window
    root = tk.Tk()
    root.withdraw()

    print("Select the folder containing the files to rename...")
    folder_path = filedialog.askdirectory(title="Select Folder")

    if not folder_path:
        print("No folder selected. Exiting.")
        input("Press Enter to close...")
        return

    # Set the default string
    default_str = "hhd800.com@"
    
    # Ask for the string to remove, showing the default
    prompt = f"Enter the string to remove (Press Enter for default '{default_str}'): "
    user_input = input(prompt).strip()

    # If the user just pressed Enter, use the default. 
    # Otherwise, use what they typed.
    remove_str = user_input if user_input != "" else default_str

    print(f"Targeting string: '{remove_str}'")

    # Reminder about invalid Windows filename characters
    invalid = '<>:"/\\|?*'
    for ch in invalid:
        if ch in remove_str:
            print("Note: The character '" + ch + "' is not allowed in Windows filenames.")
            print("If you think that character is in your files, it is not. Your eyes are lying to you.")
            input("Press Enter to close...")
            return

    renamed_count = 0

    for filename in os.listdir(folder_path):
        old_path = os.path.join(folder_path, filename)

        if not os.path.isfile(old_path):
            continue

        if remove_str in filename:
            new_filename = filename.replace(remove_str, "")
            
            # Avoid empty name or collisions
            if new_filename.strip() == "":
                print("Skipping file with empty result name: " + filename)
                continue

            new_path = os.path.join(folder_path, new_filename)

            # If target exists, add a numeric suffix
            if os.path.exists(new_path):
                base, ext = os.path.splitext(new_filename)
                i = 1
                while True:
                    candidate = base + "_" + str(i) + ext
                    candidate_path = os.path.join(folder_path, candidate)
                    if not os.path.exists(candidate_path):
                        new_path = candidate_path
                        new_filename = candidate
                        break
                    i += 1

            try:
                os.rename(old_path, new_path)
                print("Renamed: " + filename + " -> " + new_filename)
                renamed_count += 1
            except Exception as e:
                print(f"Error renaming {filename}: {e}")

    if renamed_count == 0:
        print("No files contained that string.")
    else:
        print("Done. " + str(renamed_count) + " file(s) renamed.")

    input("Press Enter to close...")

if __name__ == "__main__":
    main()