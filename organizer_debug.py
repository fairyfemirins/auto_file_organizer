#!/usr/bin/env python3
"""
Auto File Organizer - Debug Version
"""

import os
import shutil
import sys

# File type categories and their extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".md"],
}

def create_category_dirs(watch_dir):
    """Create subdirectories for each file category."""
    for category in FILE_CATEGORIES:
        os.makedirs(os.path.join(watch_dir, category), exist_ok=True)

def organize_file(file_path, watch_dir):
    """Move the file to the appropriate category directory."""
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    print(f"Processing: {file_path} (Extension: {ext})")
    
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            dest_dir = os.path.join(watch_dir, category)
            dest_path = os.path.join(dest_dir, os.path.basename(file_path))
            
            # Avoid overwriting existing files
            counter = 1
            while os.path.exists(dest_path):
                name, ext = os.path.splitext(os.path.basename(file_path))
                dest_path = os.path.join(dest_dir, f"{name}_{counter}{ext}")
                counter += 1
            
            shutil.move(file_path, dest_path)
            print(f"Moved: {file_path} -> {dest_path}")
            return
    
    print(f"No category for: {file_path}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 organizer.py /path/to/directory")
        sys.exit(1)
    
    watch_dir = sys.argv[1]
    if not os.path.isdir(watch_dir):
        print(f"Error: Directory '{watch_dir}' does not exist.")
        sys.exit(1)
    
    print(f"Organizing files in: {watch_dir}")
    create_category_dirs(watch_dir)
    
    for filename in os.listdir(watch_dir):
        file_path = os.path.join(watch_dir, filename)
        if os.path.isfile(file_path):
            organize_file(file_path, watch_dir)

if __name__ == "__main__":
    main()