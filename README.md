# Auto File Organizer

A Python script to automatically organize files in a directory based on their file extensions. This tool is designed to help users keep their directories clean by moving files into categorized subdirectories (e.g., `Images/`, `Documents/`).

## Features
- Organizes files into subdirectories based on their extensions.
- Supports a wide range of file types (images, documents, videos, music, archives, code).
- Avoids overwriting existing files by appending a counter to the filename.
- Simple and easy to use.

## Requirements
- Python 3.6+
- `watchdog` library (for monitoring directories)

## Installation
1. Clone this repository or download the script:
   ```bash
   git clone https://github.com/femirins/auto_file_organizer.git
   cd auto_file_organizer
   ```

2. Install the required dependencies:
   ```bash
   pip install watchdog
   ```

## Usage
1. Run the script and specify the directory you want to organize:
   ```bash
   python3 organizer.py /path/to/directory
   ```

2. The script will create subdirectories for each file category and move the files accordingly.

## Example
Before:
```
/path/to/directory/
    test.jpg
    test.pdf
    test.mp4
```

After:
```
/path/to/directory/
    Images/
        test.jpg
    Documents/
        test.pdf
    Videos/
        test.mp4
```

## Technical Architecture
- **Language:** Python 3
- **Libraries:** `watchdog` (for monitoring file system events), `os`, `shutil` (for file operations)
- **File Categories:** Predefined categories for common file types (e.g., images, documents, videos).
- **Avoiding Overwrites:** If a file with the same name already exists in the destination directory, the script appends a counter to the filename (e.g., `test_1.jpg`).

## Limitations
- The script currently organizes files based on their extensions. Custom categories or rules are not supported.
- The `watchdog` functionality for monitoring directories in real-time may not work as expected in all environments. The script also includes a fallback to organize existing files.

## Future Improvements
- Add support for custom file categories and rules.
- Improve the `watchdog` event handling for real-time monitoring.
- Add a GUI for easier configuration and usage.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.