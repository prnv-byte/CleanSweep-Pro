# CleanSweep Pro 🧹

**CleanSweep Pro** is a dual-mode (CLI & GUI) automation tool designed to declutter chaotic directories. It instantly organizes files into semantic folders (Images, Documents, Installers, etc.) based on their extensions.

## 🚀 Features
* **Dual Interface:** Runs as a **CLI** for scripts/automation and a **Modern GUI** (using `customtkinter`) for interactive use.
* **Safety First:** Includes a **Dry Run** mode (default) to simulate moves before touching the filesystem.
* **Threaded Performance:** File operations run on a background thread, ensuring the UI never freezes during large tasks.
* **Conflict Handling:** Automatically skips files if a duplicate already exists in the destination.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/CleanSweep-Pro.git](https://github.com/YOUR_USERNAME/CleanSweep-Pro.git)
    cd CleanSweep-Pro
    ```

2.  **Install Dependencies:**
    This project uses `customtkinter` for the modern UI.
    ```bash
    python -m pip install customtkinter
    ```

## 💻 Usage

### Option 1: Graphical Interface (GUI)
Simply run the script without arguments:
```bash
python clean_folder.py