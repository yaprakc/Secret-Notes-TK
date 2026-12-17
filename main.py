from tkinter import *
import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk, Image
import base64
import hashlib

window = tk.Tk()
window.title("Secret Notes")
window.geometry("500x550")

FileName = "E:\Desktop\secretnote.txt"

def _xor_crypt(data_bytes: bytes, key: str) -> bytes:
    key_stream = hashlib.sha256(key.encode("utf-8")).digest()
    return bytes(
        b ^ key_stream[i % len(key_stream)] for i, b in enumerate(data_bytes)
    )


def encrypt_text(plain_text: str, key: str) -> str:
    encrypted_bytes = _xor_crypt(plain_text.encode("utf-8"), key)
    return base64.urlsafe_b64encode(encrypted_bytes).decode("utf-8")


def decrypt_text(cipher_text: str, key: str) -> str:
    raw_bytes = base64.urlsafe_b64decode(cipher_text.encode("utf-8"))
    decrypted_bytes = _xor_crypt(raw_bytes, key)
    return decrypted_bytes.decode("utf-8")

def encrypt():
    title = title_entry.get().strip()
    secret_message = text_box.get("1.0", tk.END).strip()
    master_key = key_entry.get().strip()

    missing = []
    if not title:
        missing.append("Title ")
    if not secret_message:
        missing.append("Secret Note ")
    if not master_key:
        missing.append("Key")

    if missing:
        messagebox.showwarning(
            "Incomplete information",
            "Please fill in the blanks:\n- " + "\n- ".join(missing),
        )
        return

    encrypted_message = encrypt_text(secret_message, master_key)

    try:
        with open(FileName, "a", encoding="utf-8") as file:
            file.write(f"TITLE: {title}\n")
            file.write(f"ENCRYPTED: {encrypted_message}\n")
            file.write("-" * 40 + "\n")
    except OSError as e:
        messagebox.showerror("File Error", f"File couldn't be saved:\n{e}")
        return

    text_box.delete("1.0", tk.END)
    text_box.insert("1.0", encrypted_message)

    title_entry.delete(0, tk.END)
    text_box.delete("1.0", tk.END)  # Textbox'ı temizler
    key_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success."
    )

def decrypt():
    cipher_text = text_box.get("1.0", tk.END).strip()
    master_key = key_entry.get().strip()

    missing = []
    if not cipher_text:
        missing.append("Encrypted Text")
    if not master_key:
        missing.append("Key")

    if missing:
        messagebox.showwarning(
            "Incomplete information",
            "Please enter everything correctly:\n- " + "\n- ".join(missing),
        )
        return

    try:
        decrypted_message = decrypt_text(cipher_text, master_key)
        text_box.delete("1.0", tk.END)
        text_box.insert("1.0", decrypted_message)
    except Exception:
        messagebox.showerror(
            "Eror",
            "Make sure you have entered everything correctly.",
        )
    key_entry.delete(0, tk.END)


img_size = Image.open("secret.jpg").resize((100, 100))
img = ImageTk.PhotoImage(img_size)
Label(window, image=img).pack(pady=20)

label = tk.Label(window, text=" Enter your title ", font=("Arial", 12, "bold"))
label.pack(pady=5)

title_entry = tk.Entry()
title_entry.pack(pady=5)

text_box = tk.Text(window, width=40, height=10)
text_box.pack(pady=10)

label1 = tk.Label(window, text=" Enter master key ", font=("Arial", 12, "bold"))
label1.pack(pady=5)

key_entry = tk.Entry()
key_entry.pack(pady=5)

button_en = tk.Button(text="Save & Encrypt", command=encrypt)
button_en.pack(pady=2)

button_dec = tk.Button(text=" Decrypt", command=decrypt)
button_dec.pack(pady=2)

mainloop()
