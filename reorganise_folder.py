import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
import shutil
from datetime import datetime

def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()

    root = tk.Tk()
    root.title('Reorganise')
    root.geometry('300x200')

    labFrame = ttk.Labelframe(root, text='Reorganise by')
    labFrame.pack()

    opts = ['Date', 'File Type']
    selected = tk.StringVar()
    second_selected = tk.StringVar()

    def on_cbox_update(event):

        if hasattr(on_cbox_update, 'second_cbox') and on_cbox_update.second_cbox.winfo_exists():
            on_cbox_update.second_cbox.destroy()

        if selected.get() == 'Date':
            on_cbox_update.second_cbox = ttk.Combobox(labFrame, values=['Month', 'Year'], state='readonly', textvariable=second_selected)
            on_cbox_update.second_cbox.current(0)
            btn.pack_forget()
            on_cbox_update.second_cbox.pack(pady=10)
            btn.pack(pady=10)

    combo = ttk.Combobox(labFrame, textvariable=selected, values=opts, state='readonly')
    combo.current(1)
    combo.pack(pady=10)
    combo.bind('<<ComboboxSelected>>', on_cbox_update)

    def on_submit():
        choice = selected.get()
        okay = messagebox.askokcancel('Reorganising...', f'Collecting files and sorting them by {choice.lower()}. Continue?')
        if not okay:
            return
        root.destroy()

        if choice == 'Date':
            reorg_by_date(folder, second_selected.get())
        elif choice == 'File Type':
            reorg_by_type(folder)

    btn = ttk.Button(labFrame, command=on_submit, text='OK')
    btn.pack(pady=10)

    root.mainloop()

def reorg_by_date(folder, component):
    comp_codes = {'Year': '%Y',
                  'Month': '%B'}
    for file in os.listdir(folder):
        if os.path.splitext(file)[1] == '':
            continue
        date_str = datetime.fromtimestamp(os.path.getmtime(os.path.join(folder, file))).strftime(comp_codes[component])
        target_folder = os.path.join(folder, date_str)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(os.path.join(folder, file), os.path.join(target_folder, file))

def reorg_by_type(folder):
    for file in os.listdir(folder):
        file_ext = os.path.splitext(file)[1]
        if file_ext == '':
            continue
        target_folder = os.path.join(folder, file_ext)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(os.path.join(folder, file), os.path.join(target_folder, file))

if __name__ == '__main__':
    main()
