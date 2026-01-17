import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

# --- Main Window ---
root = tk.Tk()
root.title("Simple Translator")
root.geometry("400x280")  # Slightly taller for copy button

# --- Labels ---
tk.Label(root, text="Enter text:").pack(pady=5)
text_entry = tk.Entry(root, width=50)
text_entry.pack()

tk.Label(root, text="Source Language (e.g., en):").pack(pady=5)
src_entry = tk.Entry(root)
src_entry.pack()

tk.Label(root, text="Target Language (e.g., es):").pack(pady=5)
dest_entry = tk.Entry(root)
dest_entry.pack()

result_label = tk.Label(root, text="", fg="blue", wraplength=380)
result_label.pack(pady=10)

# --- Translate Function ---
def translate_text():
    text = text_entry.get()
    src = src_entry.get()
    dest = dest_entry.get()
    if not text or not src or not dest:
        result_label.config(text="Please fill all fields.")
        return
    try:
        translated = GoogleTranslator(source=src, target=dest).translate(text)
        result_label.config(text=translated)
    except Exception as e:
        result_label.config(text=f"Error: {e}")

# --- Copy Function ---
def copy_text():
    root.clipboard_clear()
    root.clipboard_append(result_label.cget("text"))
    result_label.config(text=result_label.cget("text") + "  (Copied!)")

# --- Buttons ---
tk.Button(root, text="Translate", command=translate_text).pack(pady=5)
tk.Button(root, text="Copy Translated Text", command=copy_text).pack(pady=5)

root.mainloop()
