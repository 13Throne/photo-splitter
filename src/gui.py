# ================================================
# src/gui.py - ORNATE VICTORIAN v4
# ================================================

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
import os
import json
from image_processor import split_scan
import pywinstyles

class PhotoSplitterGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Photo Splitter • Archive & Preserve")
        self.geometry("1160x980")
        self.minsize(1160, 980)
        
        ctk.set_appearance_mode("light")
        
        self.files = []
        self.output_folder = ctk.StringVar(value="")
        self.config_file = "config.json"
        
        self.load_last_output_folder()
        self.setup_ui()

    def load_last_output_folder(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    last = config.get("output_folder")
                    if last and os.path.exists(last):
                        self.output_folder.set(last)
            except:
                pass

    def save_output_folder(self, folder):
        try:
            with open(self.config_file, 'w') as f:
                json.dump({"output_folder": folder}, f)
        except:
            pass

    def setup_ui(self):
        self.configure(fg_color="#F9F5F0")   # Warm parchment/eggshell

        # Main container
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=40, pady=30)

        # === LEFT: Title Panel ===
        left = ctk.CTkFrame(main, fg_color="transparent", width=420)
        left.pack(side="left", fill="y", padx=(0, 30))

        # Top corner swirl
        ctk.CTkLabel(left, text="❦ ❦ ❦", font=ctk.CTkFont(size=32), text_color="#8B6F5E").pack(pady=10)

        title = ctk.CTkLabel(left, text="Photo Splitter", 
                            font=ctk.CTkFont(family="Georgia", size=54, weight="bold"),
                            text_color="#2C1F1F")
        title.pack(pady=8)

        subtitle = ctk.CTkLabel(left, text="Preserving Family Memories Since 2025", 
                               font=ctk.CTkFont(family="Georgia", size=18, slant="italic"),
                               text_color="#5C4A4A")
        subtitle.pack()

        ctk.CTkLabel(left, text="❦ ❦ ❦", font=ctk.CTkFont(size=32), text_color="#8B6F5E").pack(pady=20)

        # === RIGHT: Main Content Panel ===
        content = ctk.CTkFrame(main, fg_color="#FAF6EF", corner_radius=28, 
                              border_width=6, border_color="#D4C3A8")
        content.pack(side="right", fill="both", expand=True)

        # Top decorative line
        ctk.CTkLabel(content, text="∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼", 
                    font=ctk.CTkFont(size=20), text_color="#A68A6D").pack(pady=(25,5))

        # Drop Zone
        drop_label = ctk.CTkLabel(content, text="📥 DROP YOUR SCANNED PHOTOS HERE",
                                 font=ctk.CTkFont(size=20, weight="bold"),
                                 text_color="#3C2F2F")
        drop_label.pack(pady=20)

        pywinstyles.apply_dnd(content, self.on_drop)

        # File List (squished)
        self.file_listbox = tk.Listbox(content, height=10, bg="#FAF6EF", fg="#2C1F1F",
                                      font=("Georgia", 11), selectmode=tk.MULTIPLE,
                                      relief="flat", highlightthickness=0)
        self.file_listbox.pack(fill="both", padx=55, pady=12, expand=True)

        # Buttons
        btn_frame = ctk.CTkFrame(content, fg_color="transparent")
        btn_frame.pack(pady=15)

        ctk.CTkButton(btn_frame, text="📁 Browse Images", width=200, height=52,
                     corner_radius=12, fg_color="#8B6F5E", hover_color="#6B5B5B",
                     font=ctk.CTkFont(size=16), command=self.browse_files).pack(side="left", padx=12)

        ctk.CTkButton(btn_frame, text="Clear List", width=150, height=52,
                     corner_radius=12, fg_color="#A68A6D", hover_color="#8B6F5E",
                     font=ctk.CTkFont(size=16), command=self.clear_list).pack(side="left", padx=12)

        # Output Folder
        folder_frame = ctk.CTkFrame(content, fg_color="transparent")
        folder_frame.pack(fill="x", padx=60, pady=20)

        ctk.CTkLabel(folder_frame, text="Destination Folder", 
                    font=ctk.CTkFont(family="Georgia", size=16, weight="bold"),
                    text_color="#3C2F2F").pack(anchor="w", pady=6)

        folder_entry = ctk.CTkEntry(folder_frame, textvariable=self.output_folder, 
                                   height=46, corner_radius=12)
        folder_entry.pack(fill="x", pady=6)

        ctk.CTkButton(folder_frame, text="Choose Folder", height=46, corner_radius=12,
                     fg_color="#8B6F5E", command=self.choose_output_folder).pack(pady=8)

        # Big Process Button
        self.process_btn = ctk.CTkButton(content, text="🖼️  PROCESS ALL IMAGES",
                                       font=ctk.CTkFont(family="Georgia", size=28, weight="bold"),
                                       height=92, corner_radius=24,
                                       fg_color="#5C4A4A", hover_color="#3C2F2F",
                                       command=self.process_images)
        self.process_btn.pack(pady=35, padx=80, fill="x")

        # Bottom flourish
        ctk.CTkLabel(content, text="∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼", 
                    font=ctk.CTkFont(size=20), text_color="#A68A6D").pack(pady=(5,25))

        self.status = ctk.CTkLabel(content, text="Ready to preserve your family legacy", 
                                  text_color="#6B5B5B", font=ctk.CTkFont(size=14))
        self.status.pack(pady=10)

    # Event Handlers (same as before)
    def on_drop(self, files):
        if isinstance(files, str): files = [files]
        added = 0
        for file_path in files:
            if os.path.isfile(file_path) and file_path.lower().endswith(('.png','.jpg','.jpeg','.tiff','.bmp','.tif')):
                if file_path not in self.files:
                    self.files.append(file_path)
                    self.file_listbox.insert(tk.END, os.path.basename(file_path))
                    added += 1
        if added > 0:
            self.status.configure(text=f"✅ {added} file(s) added", text_color="#3C8F5A")

    def clear_list(self):
        self.files.clear()
        self.file_listbox.delete(0, tk.END)
        self.status.configure(text="List cleared", text_color="#8B6F5E")

    def browse_files(self):
        files = filedialog.askopenfilenames(filetypes=[("Image files", "*.png *.jpg *.jpeg *.tiff *.bmp *.tif")])
        added = 0
        for file in files:
            if file not in self.files:
                self.files.append(file)
                self.file_listbox.insert(tk.END, os.path.basename(file))
                added += 1
        if added > 0:
            self.status.configure(text=f"✅ {added} file(s) added", text_color="#3C8F5A")

    def choose_output_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder.set(folder)
            self.save_output_folder(folder)
            self.status.configure(text=f"Folder selected", text_color="#3C8F5A")

    def process_images(self):
        if not self.files:
            self.status.configure(text="❌ Please add some images first!", text_color="red")
            return
        if not self.output_folder.get():
            self.status.configure(text="❌ Please choose an Output Folder first!", text_color="red")
            return
            
        output_path = self.output_folder.get()
        os.makedirs(output_path, exist_ok=True)
        
        self.status.configure(text="Processing...", text_color="#D4A017")
        self.update()
        
        try:
            success_count = 0
            for file_path in self.files:
                split_scan(file_path, output_path)
                success_count += 1
            self.status.configure(text=f"✅ {success_count} image(s) archived successfully.", 
                                text_color="#3C8F5A")
        except Exception as e:
            self.status.configure(text=f"❌ Error: {str(e)}", text_color="red")

if __name__ == "__main__":
    app = PhotoSplitterGUI()
    app.mainloop()