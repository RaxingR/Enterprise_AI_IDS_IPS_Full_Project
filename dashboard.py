
import tkinter as tk
from tkinter import scrolledtext

def start_dashboard():
    window = tk.Tk()
    window.title("Enterprise AI IDS Dashboard")

    text_area = scrolledtext.ScrolledText(window, width=100, height=25)
    text_area.pack()

    def refresh_logs():
        try:
            with open("logs/alerts.log", "r") as f:
                text_area.delete(1.0, tk.END)
                text_area.insert(tk.END, f.read())
        except:
            pass
        window.after(5000, refresh_logs)

    refresh_logs()
    window.mainloop()
