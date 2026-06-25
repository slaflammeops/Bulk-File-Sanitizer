# -*- coding: utf-8 -*-
import os
import tkinter as tk
from tkinter import filedialog


def main():
    root = tk.Tk()
    root.withdraw()

    print("Select the folder containing the files to rename...")
    folder_path = filedialog.askdirectory(title="Select Folder")

    if not folder_path:
        print("No folder selected. Exiting.")
        input("Press Enter to close...")
        return

    default_str = "hhd800.com@"
    user_input = input(f"Enter the string to remove (Press Enter for default '{default_str}'): ").strip()
    remove_str = user_input if user_input else default_str

    print(f"Targeting string: '{remove_str}'")

    renamed_count = 0

    for dirpath, _, filenames in os.walk(folder_path):
        for filename in filenames:
            if remove_str not in filename:
                continue

            old_path = os.path.join(dirpath, filename)
            new_filename = filename.replace(remove_str, "")

            if not new_filename.strip():
                print(f"Skipping file with empty result name: {filename}")
                continue

            new_path = os.path.join(dirpath, new_filename)

            if os.path.exists(new_path):
                base, ext = os.path.splitext(new_filename)
                i = 1
                while True:
                    candidate = f"{base}_{i}{ext}"
                    candidate_path = os.path.join(dirpath, candidate)
                    if not os.path.exists(candidate_path):
                        new_path = candidate_path
                        new_filename = candidate
                        break
                    i += 1

            try:
                os.rename(old_path, new_path)
                print(f"Renamed: {old_path} -> {new_filename}")
                renamed_count += 1
            except Exception as e:
                print(f"Error renaming {filename}: {e}")

    if renamed_count == 0:
        print("No files contained that string.")
    else:
        print(f"Done. {renamed_count} file(s) renamed.")

    input("Press Enter to close...")


if __name__ == "__main__":
    main()
