#!/usr/bin/env python3
"""
Auto File Organizer

A script to automatically organize files in a directory based on their file extensions.
Uses the `watchdog` library to monitor a directory and move files into subdirectories.

Usage:
    python3 organizer.py /path/to/directory
"""

import os
import shutil
import sys
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# File type categories and their extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".md"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".h", ".sh"],
}


class FileOrganizerHandler(FileSystemEventHandler):
    """Handles file system events and organizes files."""

    def __init__(self, watch_dir):
        self.watch_dir = watch_dir
        self.create_category_dirs()

    def create_category_dirs(self):
        """Create subdirectories for each file category."""
        for category in FILE_CATEGORIES:
            os.makedirs(os.path.join(self.watch_dir, category), exist_ok=True)

    def on_created(self, event):
        """Triggered when a file is created in the watched directory."""
        if not event.is_directory:
            self.organize_file(event.src_path)

    def organize_file(self, file_path):
        """Move the file to the appropriate category directory."""
        _, ext = os.path.splitext(file_path)
        ext = ext.lower()
        
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                dest_dir = os.path.join(self.watch_dir, category)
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
    
    print(f"Monitoring directory: {watch_dir}")
    event_handler = FileOrganizerHandler(watch_dir)
    observer = Observer()
    observer.schedule(event_handler, watch_dir, recursive=False)
    observer.start()
    
    # Organize existing files
    for filename in os.listdir(watch_dir):
        file_path = os.path.join(watch_dir, filename)
        if os.path.isfile(file_path):
            event_handler.organize_file(file_path)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    
    observer.join()


if __name__ == "__main__":
    main()