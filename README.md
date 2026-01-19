# CleanSweep-Pro 🧹

CleanSweep-Pro is a simple yet powerful **Python file organizer** that automatically sorts and cleans up messy directories by grouping files into categorized folders based on file type.

This tool works as a **Command-Line utility** (and optionally GUI if extended with a UI). It is lightweight, uses only standard libraries, and solves a real everyday problem — keeping download or project folders neat and structured.

---

## 🚀 Features

✔ Organizes files into meaningful folders  
✔ Automatically creates category folders  
✔ CLI-based, easy to use  
✔ Safe by default — doesn’t delete anything  
✔ Works with any target directory

---

## 🗃️ Supported Categories

CleanSweep-Pro groups files into folders such as:

| Category     | Extensions Example |
|--------------|---------------------|
| Images       | `.png`, `.jpg`, `.jpeg`, `.gif` |
| Documents    | `.pdf`, `.docx`, `.txt` |
| Videos       | `.mp4`, `.mkv`, `.avi` |
| Archives     | `.zip`, `.rar`, `.tar` |
| Installers   | `.exe`, `.msi` |
| Others       | Unrecognized extensions |

*You can add more categories or extensions in the script as needed.*

---

## 🧠 How It Works

When you run the script:

1. It scans all files in the given directory.
2. Detects file extensions and matches them to predefined categories.
3. Creates folders for matched categories if not present.
4. Moves files into their appropriate folders.
5. Files with unknown extensions go into an `Others` directory.

---

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/prnv-byte/CleanSweep-Pro.git
cd CleanSweep-Pro
