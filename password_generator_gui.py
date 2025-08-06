import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

def generate_password(length):
    """Generate a random password of a given length."""
    if length < 4:
        messagebox.showwarning("Warning", "Password length should be at least 4 to include all character types.")
        return None

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

    password_list = [
        random.choice(lower),
        random.choice(upper),
        random.choice(numbers),
        random.choice(symbols)
    ]

    all_chars = lower + upper + numbers + symbols
    password_list += [random.choice(all_chars) for _ in range(length - 4)]

    random.shuffle(password_list)
    return "".join(password_list)

def on_generate_button_click():
    """Handle the generate password button click event."""
    try:
        length = int(length_entry.get())
        password = generate_password(length)
        if password:
            password_var.set(password)
    except ValueError:
        messagebox.showerror("Error", "Invalid input. Please enter a number for the length.")

def copy_to_clipboard():
    """Copy the generated password to the clipboard."""
    generated_password = password_var.get()
    if generated_password:
        pyperclip.copy(generated_password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password generated to copy.")

# --- GUI Setup ---
app = tk.Tk()
app.title("Password Generator")
app.geometry("400x250")

# --- Style and Color Palette ---
style = {
    "bg": "#1B1B2A",            # Background
    "fg": "#EDEDED",            # Main Text
    "entry_bg": "#2A2A3A",      # A slightly lighter shade for entry
    "readonly_bg": "#2A2A3A",
    "button": "#FF6F61",        # Button Background
    "hover": "#FF8A65",         # Button Hover
    "accent": "#00B8A9",        # Accent Text
    "widget_fg": "#FFFFFF"       # White text for buttons for contrast
}

app.configure(bg=style["bg"]) # Main background

# --- Event Handlers for Hover Effect ---
def on_enter(e):
    e.widget.config(background=style["hover"], foreground=style["widget_fg"])

def on_leave(e):
    e.widget.config(background=style["button"], foreground=style["widget_fg"])

# --- Widgets ---
# Length input
length_frame = tk.Frame(app, bg=style["bg"])
length_frame.pack(pady=10)

tk.Label(length_frame, text="Password Length:", bg=style["bg"], fg=style["accent"]).pack(side=tk.LEFT, padx=5)
length_entry = tk.Entry(length_frame, width=5, bg=style["entry_bg"], fg=style["fg"], insertbackground=style["fg"], bd=0)
length_entry.pack(side=tk.LEFT)
length_entry.insert(0, "12") # Default length

# Generate button
generate_button = tk.Button(
    app,
    text="Generate Password",
    command=on_generate_button_click,
    bg=style["button"],
    fg=style["widget_fg"],
    activebackground=style["hover"],
    activeforeground=style["widget_fg"],
    bd=0,
    padx=10,
    pady=5
)
generate_button.pack(pady=10)
generate_button.bind("<Enter>", on_enter)
generate_button.bind("<Leave>", on_leave)

# Password display
password_var = tk.StringVar()
password_entry = tk.Entry(
    app,
    textvariable=password_var,
    state='readonly',
    width=40,
    readonlybackground=style["readonly_bg"],
    fg=style["fg"],
    bd=0
)
password_entry.pack(pady=10, ipady=5)

# Copy button
copy_button = tk.Button(
    app,
    text="COPY",
    command=copy_to_clipboard,
    bg=style["button"],
    fg=style["widget_fg"],
    activebackground=style["hover"],
    activeforeground=style["widget_fg"],
    bd=0,
    padx=10,
    pady=5
)
copy_button.pack(pady=5)
copy_button.bind("<Enter>", on_enter)
copy_button.bind("<Leave>", on_leave)

# Run the application
app.mainloop()
