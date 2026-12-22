import os
import tkinter as tk
from tkinter import filedialog, messagebox
from encryption import encrypt_file
from decryption import decrypt_file

selected_file = ""


def select_file():
    global selected_file

    selected_file = filedialog.askopenfilename(
        title="Select a File"
    )

    if selected_file:
        file_label.config(text="Selected: " + selected_file)


def encrypt():
    if not selected_file:
        messagebox.showerror("Error", "Please select a file!")
        return

    password = password_entry.get()

    if not password:
        messagebox.showerror("Error", "Enter a password!")
        return

    output_path = filedialog.asksaveasfilename(
        title="Save Encrypted File",
        defaultextension=".enc",
        initialfile=os.path.basename(selected_file) + ".enc",
        filetypes=[("Encrypted Files", "*.enc"), ("All Files", "*.*")]
    )

    if not output_path:
        return

    try:
        result = encrypt_file(selected_file, password, output_path)
        messagebox.showinfo(
            "Success",
            "File encrypted successfully!\n" + result
        )
    except Exception as error:
        messagebox.showerror("Encryption Error", str(error))


def decrypt():
    if not selected_file:
        messagebox.showerror("Error", "Please select a file!")
        return

    password = password_entry.get()

    if not password:
        messagebox.showerror("Error", "Enter a password!")
        return

    output_path = filedialog.asksaveasfilename(
        title="Save Decrypted File",
        initialfile=os.path.basename(selected_file)[:-4] + "_decrypted",
        filetypes=[("All Files", "*.*")]
    )

    if not output_path:
        return

    try:
        result = decrypt_file(selected_file, password, output_path)
        messagebox.showinfo(
            "Success",
            "File decrypted successfully!\n" + result
        )
    except Exception as error:
        messagebox.showerror("Decryption Error", str(error))


def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


root = tk.Tk()
root.title("Secure File Encryption System")
root.geometry("650x520")
root.configure(bg="#101B35")
root.resizable(False, False)

title = tk.Label(
    root,
    text="SECURE FILE ENCRYPTION",
    font=("Arial", 22, "bold"),
    bg="#101B35",
    fg="white"
)
title.pack(pady=(30, 8))

subtitle = tk.Label(
    root,
    text="Protect your confidential files with AES-256-GCM",
    font=("Arial", 11),
    bg="#101B35",
    fg="#AAB8D0"
)
subtitle.pack(pady=5)

select_button = tk.Button(
    root,
    text="SELECT FILE",
    command=select_file,
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    width=25,
    pady=10
)
select_button.pack(pady=25)

file_label = tk.Label(
    root,
    text="No file selected",
    font=("Arial", 10),
    bg="#101B35",
    fg="#AAB8D0",
    wraplength=550
)
file_label.pack(pady=5)

password_label = tk.Label(
    root,
    text="ENTER PASSWORD",
    font=("Arial", 11, "bold"),
    bg="#101B35",
    fg="white"
)
password_label.pack(pady=(25, 8))

password_frame = tk.Frame(root, bg="#101B35")
password_frame.pack()

password_entry = tk.Entry(
    password_frame,
    show="*",
    font=("Arial", 12),
    width=30
)
password_entry.pack(side="left", ipady=7)

show_button = tk.Button(
    password_frame,
    text="Show",
    command=toggle_password,
    bg="#334155",
    fg="white"
)
show_button.pack(side="left", padx=5)

encrypt_button = tk.Button(
    root,
    text="ENCRYPT FILE",
    command=encrypt,
    font=("Arial", 11, "bold"),
    bg="#16A34A",
    fg="white",
    width=25,
    pady=10
)
encrypt_button.pack(pady=(30, 12))

decrypt_button = tk.Button(
    root,
    text="DECRYPT FILE",
    command=decrypt,
    font=("Arial", 11, "bold"),
    bg="#0891B2",
    fg="white",
    width=25,
    pady=10
)
decrypt_button.pack()

footer = tk.Label(
    root,
    text="CNS MINI PROJECT | PYTHON",
    font=("Arial", 9),
    bg="#101B35",
    fg="#64748B"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
