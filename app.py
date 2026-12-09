import ctypes
import tkinter as tk
import os
from tkinter import messagebox, filedialog
import random
from datetime import date, timedelta
from PIL import ImageTk
from wallpaper import make_wallpaper, fetch_sky

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

root = tk.Tk()
root.title("APOD Painter")
W, H = root.winfo_screenwidth(), root.winfo_screenheight()

tk.Label(root, text="Date (YYYY-MM-DD)").pack(pady=(10, 0))
date_box = tk.Entry(root, justify="center")
date_box.insert(0, date.today().isoformat())
date_box.pack()

status = tk.Label(root, text=f"Screen: {W}×{H}")
status.pack()
pics = tk.Frame(root)
pics.pack(padx=10, pady=10)
original = tk.Label(pics)
original.pack(side="left", padx=5)
preview = tk.Label(pics)
preview.pack(side="left", padx=5)
current = {}


def generate():
    day = date_box.get().strip()
    status.config(text="Painting...")
    root.update()
    try:
        img = make_wallpaper(day, W, H)
        og = fetch_sky(day)
        og.thumbnail((450, 450))
    except Exception as e:
        messagebox.showerror("Couldn't paint that", str(e))
        status.config(text="")
        return
    current["img"], current["day"] = img, day

    thumb = img.copy()
    thumb.thumbnail((600, 450))
    current["tk"] = ImageTk.PhotoImage(thumb)
    preview.config(image=current["tk"])

    current["og_tk"] = ImageTk.PhotoImage(og)
    original.config(image=current["og_tk"])
    status.config(text=f"Done: {day}")


def save():
    if "img" not in current:
        return
    path = filedialog.asksaveasfilename(
        defaultextension=".png", initialfile=f"wallpaper-{current['day']}.png")
    if path:
        current["img"].save(path)
        status.config(text=f"Saved to {path}")


def set_wallpaper():
    if "img" not in current:
        return
    path = os.path.join(os.path.expanduser("~"), "APOD Painter", f"wallpaper-{current['day']}.png")
    current["img"].save(path)
    ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)
    status.config(text="Wallpaper set!")


def surprise():
    first = date(1995, 6, 16)                     
    days = (date.today() - first).days
    pick = first + timedelta(days=random.randint(0, days))
    date_box.delete(0, tk.END)
    date_box.insert(0, pick.isoformat())
    generate()


tk.Button(root, text="Paint", command=generate).pack()
tk.Button(root, text="Surprise me", command=surprise).pack()
tk.Button(root, text="Save…", command=save).pack()
tk.Button(root, text="Set as wallpaper", command=set_wallpaper).pack(pady=(0, 10))
root.mainloop()