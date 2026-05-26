import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from gui import PhotoSplitterGUI

def main():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    
    app = PhotoSplitterGUI()
    app.mainloop()

if __name__ == "__main__":
    main()