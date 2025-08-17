import tkinter as tk
from itertools import count
from PIL import Image, ImageTk, ImageSequence
import winsound
import pygame
import sys
import os

pygame.mixer.init()

# PyInstaller uyumlu yol fonksiyonu
def resource_path(relative_path):
    """PyInstaller ile exe oluşturulunca dosya yolunu ayarlamak için"""
    try:
        base_path = sys._MEIPASS  # PyInstaller geçici dizini
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Pencere oluştur
root = tk.Tk()
root.title("Senin için Kronometre! <3")
root.geometry("450x600+200+100")
root.configure(bg="#FFC0CB")
root.resizable(False, False)

themes = {
    "Pembe": "#FFC0CB",
    "Mavi": "#ADD8E6",
    "Mor": "#DDA0DD",
}

def change_theme(color):
    root.configure(bg=color)
    time_label.configure(bg=color)
    title_label.configure(bg=color)
    button_frame.configure(bg=color)
    gif_label.configure(bg=color)

# Başlık
title_label = tk.Label(
    root,
    text="⭐Senin için Kronometre!⭐",
    font=("Comic Sans MS", 18, "bold"),
    bg="#FFC0CB",
    fg="#FA5CB0"
)
title_label.pack(pady=(10,0))

# Kronometre label
time_label = tk.Label(
    root,
    text="00:00:00",
    font=("Comic Sans MS", 36, "bold"),
    fg="#ffffff",
    bg="#FFC0CB",
    padx=20,
    pady=10
)
time_label.pack(pady=20)

# GIF yükleme
main_im = Image.open(resource_path("cute.gif"))
main_frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA")) for frame in ImageSequence.Iterator(main_im)]

mola_im = Image.open(resource_path("coffe.gif")).resize((200, 200))
mola_frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA")) for frame in ImageSequence.Iterator(mola_im)]

current_frames = main_frames  # Başlangıçta ana GIF
frame_count = len(current_frames)

gif_label = tk.Label(root, bg="#FFC0CB", bd=5, relief="ridge")
gif_label.pack(pady=20)

def animate(counter=count()):
    gif_label.config(image=current_frames[next(counter) % len(current_frames)])
    root.after(100, animate)

animate()

# Kronometre değişkenleri
running = False
hours = 0
minutes = 0
seconds = 0
countdown_mode = False
remaining_seconds = 0

def update_time_label():
    global hours, minutes, seconds
    time_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")

def tick():
    global hours, minutes, seconds, running, remaining_seconds, countdown_mode
    if running:
        if countdown_mode:
            if remaining_seconds > 0:
                remaining_seconds -= 1
                hours = remaining_seconds // 3600
                minutes = (remaining_seconds % 3600) // 60
                seconds = remaining_seconds % 60
                update_time_label()
                root.after(1000, tick)
            else:
                running = False
                countdown_mode = False
                time_label.config(text="Süre doldu! ⏰")
                winsound.Beep(1000, 500)
        else:
            seconds += 1
            if seconds >= 60:
                seconds = 0
                minutes += 1
            if minutes >= 60:
                minutes = 0
                hours += 1
            update_time_label()
            root.after(1000, tick)

# Butonlar
def start_timer():
    global running, current_frames
    if not running:
        running = True
        current_frames = main_frames
        tick()
        winsound.Beep(1000, 500)
    pygame.mixer.music.stop()

def stop_timer():
    global running
    running = False

def reset_timer():
    global running, hours, minutes, seconds, current_frames
    running = False
    hours = minutes = seconds = 0
    update_time_label()
    current_frames = main_frames
    pygame.mixer.music.stop()

def set_pomodoro():
    global hours, minutes, seconds, current_frames, running, countdown_mode, remaining_seconds
    running = True
    countdown_mode = True
    remaining_seconds = 25 * 60
    hours = remaining_seconds // 3600
    minutes = (remaining_seconds % 3600) // 60
    seconds = remaining_seconds % 60
    update_time_label()
    current_frames = main_frames
    winsound.Beep(1000, 500)
    tick()

def set_countdown(mins):
    global hours, minutes, seconds, current_frames, running, countdown_mode, remaining_seconds
    running = False
    countdown_mode = True
    remaining_seconds = mins * 60
    hours = remaining_seconds // 3600
    minutes = (remaining_seconds % 3600) // 60
    seconds = remaining_seconds % 60
    update_time_label()
    current_frames = main_frames
    pygame.mixer.music.stop()

def pause_timer():
    global running, current_frames
    running = False
    time_label.config(text="MOLA ☕")
    current_frames = mola_frames
    pygame.mixer.music.load(resource_path("music.mp3"))
    pygame.mixer.music.play()

def quit_program():
    global running
    running = False
    root.destroy()

root.protocol("WM_DELETE_WINDOW", quit_program)

# Butonları yerleştir
button_frame = tk.Frame(root, bg="#FFC0CB")
button_frame.pack(pady=20)

tk.Button(button_frame, text="Başlat", command=start_timer,
          bg="#FF69B4", fg="white", width=10).pack(side="left", padx=5)
tk.Button(button_frame, text="Durdur", command=stop_timer,
          bg="#FF69B4", fg="white", width=10).pack(side="left", padx=5)
tk.Button(button_frame, text="Sıfırla", command=reset_timer,
          bg="#FF69B4", fg="white", width=10).pack(side="left", padx=5)
tk.Button(button_frame, text="Mola", command=pause_timer,
          bg="#FF69B4", fg="white", width=10).pack(side="left", padx=5)
tk.Button(button_frame, text="Pomodoro", command=set_pomodoro,
          bg="#FF69B4", fg="white", width=10).pack(side="left", padx=5)

# Tema seçimi
theme_frame = tk.Frame(root, bg="#FFC0CB")
theme_frame.pack(pady=10)

for theme_name, color in themes.items():
    tk.Button(
        theme_frame,
        text=theme_name,
        command=lambda c=color: change_theme(c),
        bg=color,
        fg="white",
        width=10
    ).pack(side="left", padx=5)

root.mainloop()
