import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", tk.END)
    try:
        translated = GoogleTranslator(source='auto', target='hi').translate(text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        output_text.insert(tk.END, str(e))

# Create main window
root = tk.Tk()
root.title("Language Translator")
root.geometry("500x400")

# Language options
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es"
}

# Variables
src_lang_var = tk.StringVar(value="en")
dest_lang_var = tk.StringVar(value="hi")

# Input text
tk.Label(root, text="Enter Text").pack()
input_text = tk.Text(root, height=5)
input_text.pack()

# Language selection
frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="From").grid(row=0, column=0)
src_lang_menu = ttk.Combobox(frame, values=list(languages.keys()))
src_lang_menu.current(0)
src_lang_menu.grid(row=0, column=1)

tk.Label(frame, text="To").grid(row=0, column=2)
dest_lang_menu = ttk.Combobox(frame, values=list(languages.keys()))
dest_lang_menu.current(1)
dest_lang_menu.grid(row=0, column=3)

# Update language codes
def update_langs(event):
    src_lang_var.set(languages[src_lang_menu.get()])
    dest_lang_var.set(languages[dest_lang_menu.get()])

src_lang_menu.bind("<<ComboboxSelected>>", update_langs)
dest_lang_menu.bind("<<ComboboxSelected>>", update_langs)

# Translate button
tk.Button(root, text="Translate", command=translate_text).pack(pady=10)

# Output text
tk.Label(root, text="Translated Text").pack()
output_text = tk.Text(root, height=5)
output_text.pack()

# Run app
root.mainloop()