import tkinter as tk
from tkinter import scrolledtext

def Caesar_cipher(text, shift, mode="Encrypt"):
    result = ""
    if mode == "Decrypt":
        shift = -shift

    i = 0
    while i < len(text):
        character = text[i]
        if character.isalpha():
            if character.isupper():
                base = ord('A')
                position = ord(character) - base
                new_position = (position + shift) % 26
                result += chr(new_position + base)
            else:
                base = ord('a')
                position = ord(character) - base
                new_position = (position + shift) % 26
                result += chr(new_position + base)
        else:
            result += character
        i += 1
    return result

def encode_text():
    plain_text = input_text.get("1.0", tk.END).strip()
    if not plain_text:
        return
    encrypted = Caesar_cipher(plain_text, 3, "Encrypt") 
    encrypted_box.delete("1.0", tk.END)
    encrypted_box.insert(tk.END, encrypted)

def decode_text():
    encrypted_text = encrypted_box.get("1.0", tk.END).strip()
    if not encrypted_text:
        return
    decoded = Caesar_cipher(encrypted_text, 3, "Decrypt")  # fixed shift = 3
    decoded_box.delete("1.0", tk.END)
    decoded_box.insert(tk.END, decoded)

root = tk.Tk()
root.title("Caesar Cipher UI")

tk.Label(root, text="Enter Text:").pack()
input_text = scrolledtext.ScrolledText(root, height=10, width=100)
input_text.pack()

encode_btn = tk.Button(root, text="Encode", command=encode_text)
encode_btn.pack()

tk.Label(root, text="Encrypted Text:").pack()
encrypted_box = scrolledtext.ScrolledText(root, height=10, width=100)
encrypted_box.pack()

decode_btn = tk.Button(root, text="Decode", command=decode_text)
decode_btn.pack()

tk.Label(root, text="Decoded Text:").pack()
decoded_box = scrolledtext.ScrolledText(root, height=10, width=100)
decoded_box.pack()

root.mainloop()