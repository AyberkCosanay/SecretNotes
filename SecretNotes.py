import tkinter
from tkinter import*
from tkinter import messagebox
from PIL import Image, ImageTk
import os

def xor_crypt(text,key):
    key_len = len(key)
    return ''.join(chr(ord(c) ^ ord(key[i % key_len])) for i, c in enumerate(text))


def save_note():
    title_text = e1.get().strip()
    secret_text = t1.get("1.0", "end").strip()
    master_key = e2.get().strip()

    if title_text == "":
        status_label.config(text="Please enter a title")
        return
    if master_key == "":
        status_label.config(text="Please enter a master key")
        return

    folder = "SecretNotes"
    os.makedirs(folder, exist_ok=True)
    full_path = os.path.join(folder, title_text + ".txt")

    encrypted_text = xor_crypt(secret_text, master_key)

    with open(full_path, "w", encoding= "utf-8") as f:
        f.write(encrypted_text)

    status_label.config(text=f"{title_text}.txt created!")
    messagebox.showinfo("Folder saved!", f"Folder saved here:\n{full_path}")

def decrypt_note():
    title_text = e1.get().strip()
    master_key = e2.get().strip()

    if title_text == "":
        status_label.config(text="Please enter a title")
        return
    if master_key == "":
        status_label.config(text="Please enter a master key")
        return

    folder = "SecretNotes"
    full_path = os.path.join(folder, title_text + ".txt")

    if not os.path.exists(full_path):
        status_label.config(text="Folder not found!")
        return

    with open(full_path, "r", encoding = "utf-8") as f:
        encrypted_text = f.read()

    decrypted_text = xor_crypt(encrypted_text, master_key)

    with open(full_path, "w", encoding = "utf-8") as f:
        f.write(decrypted_text)

    status_label.config(text=f"{title_text}.txt decrypted!")



SecretNotesWindow = tkinter.Tk()
SecretNotesWindow.title("Secret Notes")
SecretNotesWindow.geometry("400x400")


original_image = Image.open("secretnotes1.png")
resized_image = original_image.resize((100,100))

tk_image = ImageTk.PhotoImage(resized_image)


image_label = tkinter.Label(SecretNotesWindow, image=tk_image)
image_label.image = tk_image
image_label.pack()


w1 = Label(SecretNotesWindow, text="Enter your title")
w1.pack()
e1 = Entry(SecretNotesWindow)
e1.pack()


w2 = Label(SecretNotesWindow, text="Enter your secret")
w2.pack()
t1 = Text(SecretNotesWindow, width=30, height=20)
t1.pack()

w3 = Label(SecretNotesWindow, text="Enter your masterkey")
w3.pack()
e2 = Entry(SecretNotesWindow)
e2.pack()

b1 = Button(SecretNotesWindow, text="Save&Ecrypt", command=save_note)
b1.pack()

status_label = tkinter.Label(SecretNotesWindow, text="")
status_label.pack()


b2= Button(SecretNotesWindow, text="Decrypt", command=decrypt_note)
b2.pack()






SecretNotesWindow.mainloop()




