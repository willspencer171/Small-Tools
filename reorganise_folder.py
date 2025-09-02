import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
import shutil
from datetime import datetime

def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()

    root = tk.Tk()
    root.title("Reorganise")
    root.geometry("300x150")

    labFrame = ttk.Labelframe(root, text="Reorganise by")
    labFrame.pack()

    opts = ['Date', 'File Type']
    selected = tk.StringVar()

    combo = ttk.Combobox(labFrame, textvariable=selected, values=opts, state='readonly')
    combo.current(0)
    combo.pack(pady=10)

    def on_submit():
        choice = selected.get()
        messagebox.showinfo('Reorganising...', f'Collecting files and sorting them by {choice}')
        root.destroy()

        if choice == 'Date':
            reorg_by_date(folder)
        elif choice == 'File Type':
            reorg_by_type(folder)

    btn = ttk.Button(labFrame, command=on_submit, text='OK')
    btn.pack(pady=10)

    root.mainloop()

def reorg_by_date(folder):
    for file in os.listdir(folder):
        date_str = datetime.fromtimestamp(os.path.getctime(os.path.join(folder, file))).strftime("%Y")
        target_folder = os.path.join(folder, date_str)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(os.path.join(folder, file), os.path.join(target_folder, file))

def reorg_by_type(folder):
    for file in os.listdir(folder):
        file_ext = os.path.splitext(file)[1]
        target_folder = os.path.join(folder, file_ext)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(os.path.join(folder, file), os.path.join(target_folder, file))

if __name__ == "__main__":
    main()
