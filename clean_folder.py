import argparse
import shutil
import sys
import os
import time
import threading
from pathlib import Path

# --- EXTERNAL UI LIBRARY ---
# You must run: pip install customtkinter
import customtkinter as ctk 
from tkinter import filedialog, messagebox

# --- CONFIGURATION & LOGIC ---
FILE_MAPPINGS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".md"},
    "Archives": {".zip", ".rar", ".tar", ".gz", ".7z", ".iso"},
    "Installers": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".apk"},
    "Code": {".py", ".js", ".html", ".css", ".cpp", ".cs", ".json", ".sql"},
    "Media": {".mp4", ".mp3", ".wav", ".avi", ".mov", ".mkv"}
}

def get_category(file_extension):
    for category, extensions in FILE_MAPPINGS.items():
        if file_extension.lower() in extensions:
            return category
    return "Others"

def organize_logic(target_dir, dry_run=False, log_callback=None, progress_callback=None, finish_callback=None):
    target_path = Path(target_dir)
    if not target_path.exists():
        if log_callback: log_callback(f"❌ Error: Directory not found.")
        return

    files = [f for f in target_path.iterdir() if not f.is_dir() and not f.name.startswith('.')]
    total_files = len(files)
    
    if total_files == 0:
        if log_callback: log_callback("⚠️ The folder is empty.")
        if finish_callback: finish_callback()
        return

    moved_count = 0
    
    for index, file_path in enumerate(files):
        # Update UI less frequently to keep it smooth
        if progress_callback:
            progress_callback((index + 1) / total_files)

        category = get_category(file_path.suffix)
        dest_folder = target_path / category
        dest_path = dest_folder / file_path.name

        if not dry_run:
            try:
                dest_folder.mkdir(exist_ok=True)
                if dest_path.exists():
                    if log_callback: log_callback(f"⏭️ Skipped: {file_path.name}")
                else:
                    shutil.move(str(file_path), str(dest_path))
                    moved_count += 1
                    if log_callback: log_callback(f"✅ Moved: {file_path.name} -> {category}")
            except Exception as e:
                if log_callback: log_callback(f"❌ Error: {e}")
        else:
            # Simulation
            moved_count += 1
            if log_callback: log_callback(f"🔎 [Dry Run] Plan: {file_path.name} -> {category}")
            time.sleep(0.02) # Artificial delay for visual effect

    if finish_callback:
        status = "Simulation Complete" if dry_run else "Organization Complete"
        finish_callback(f"{status}: {moved_count} files processed.")

# --- MODERN GUI ---
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("CleanSweep Pro")
        self.geometry("700x600")
        ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
        ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

        # Grid Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # 1. Header
        self.header_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        
        self.title_label = ctk.CTkLabel(self.header_frame, text="CleanSweep Pro", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(side="left")
        
        self.subtitle_label = ctk.CTkLabel(self.header_frame, text="v2.0 | Automated File Organizer", text_color="gray")
        self.subtitle_label.pack(side="left", padx=10, pady=(10, 0))

        # 2. Controls Area
        self.controls_frame = ctk.CTkFrame(self)
        self.controls_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        
        # Path Selection
        self.path_label = ctk.CTkLabel(self.controls_frame, text="Target Directory:", anchor="w")
        self.path_label.pack(padx=20, pady=(15, 5), anchor="w")
        
        self.path_row = ctk.CTkFrame(self.controls_frame, fg_color="transparent")
        self.path_row.pack(fill="x", padx=20, pady=(0, 15))
        
        self.path_entry = ctk.CTkEntry(self.path_row, placeholder_text="/Select/Your/Folder/...")
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.browse_btn = ctk.CTkButton(self.path_row, text="Browse", width=100, command=self.browse_folder)
        self.browse_btn.pack(side="right")

        # Switches & Actions
        self.options_row = ctk.CTkFrame(self.controls_frame, fg_color="transparent")
        self.options_row.pack(fill="x", padx=20, pady=(0, 20))
        
        self.dry_run_switch = ctk.CTkSwitch(self.options_row, text="Dry Run (Safe Mode)")
        self.dry_run_switch.select() # Default to On
        self.dry_run_switch.pack(side="left")
        
        self.run_btn = ctk.CTkButton(self.options_row, text="START CLEANING", fg_color="#2CC985", hover_color="#229A65", text_color="white", font=("Arial", 12, "bold"), command=self.start_thread)
        self.run_btn.pack(side="right")

        # 3. Log & Progress Area
        self.log_frame = ctk.CTkFrame(self)
        self.log_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=(10, 20))
        self.log_frame.grid_columnconfigure(0, weight=1)
        self.log_frame.grid_rowconfigure(1, weight=1)

        self.progress_bar = ctk.CTkProgressBar(self.log_frame)
        self.progress_bar.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        self.progress_bar.set(0)

        self.log_box = ctk.CTkTextbox(self.log_frame, font=("Consolas", 12))
        self.log_box.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.log_box.insert("0.0", "System Ready...\n")
        self.log_box.configure(state="disabled")

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, folder)

    def log_message(self, msg):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def update_progress(self, val):
        self.progress_bar.set(val)

    def on_finish(self, msg):
        self.log_message("-" * 30)
        self.log_message(msg)
        self.run_btn.configure(state="normal", text="START CLEANING")
        self.progress_bar.set(1)

    def start_thread(self):
        path = self.path_entry.get()
        if not path:
            self.log_message("⚠️ Please select a folder first!")
            return

        self.run_btn.configure(state="disabled", text="RUNNING...")
        self.progress_bar.set(0)
        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.configure(state="disabled")
        
        is_dry_run = self.dry_run_switch.get()

        # Run logic in a separate thread to keep GUI responsive
        threading.Thread(target=self.run_logic, args=(path, is_dry_run), daemon=True).start()

    def run_logic(self, path, is_dry_run):
        organize_logic(
            path, 
            dry_run=is_dry_run, 
            log_callback=self.log_message,
            progress_callback=self.update_progress,
            finish_callback=self.on_finish
        )

# --- ENTRY POINT ---
if __name__ == "__main__":
    # Check if run via CLI
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser()
        parser.add_argument("path", help="Directory to organize")
        parser.add_argument("--dry-run", action="store_true", help="Simulate without moving")
        args = parser.parse_args()
        organize_logic(args.path, args.dry_run, log_callback=print)
    else:
        app = App()
        app.mainloop()