import tkinter as tk
from apps import theme

def open_app(root):
    win = tk.Toplevel(root)
    win.title("My First App")
    win.geometry("400x300")
    win.configure(bg=theme.c("bg"))
    tk.Label(win, text="Привет из магазина Hasom-OS!", 
             bg=theme.c("bg"), fg=theme.c("text"), 
             font=("Arial", 14, "bold")).pack(pady=50)
