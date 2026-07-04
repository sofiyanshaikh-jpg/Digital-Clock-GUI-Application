import tkinter as tk
from time import strftime
from datetime import datetime

# Main 
root = tk.Tk()
root.title("Smart Digital Clock")
root.geometry("600x350")
root.configure(bg="#1e1e2f")

# 12/24 hour  flag
is_24 = False

# functions
def toggle_format():
    global is_24
    is_24 = not is_24


def time():
    now = datetime.now()

    # Time format
    if is_24:
        current_time = strftime("%H:%M:%S")
    else:
        current_time = strftime("%I:%M:%S %p")

    time_label.config(text=current_time)

    # Date
    date_label.config(text=now.strftime("%d %B %Y"))

    # Day
    day_label.config(text=now.strftime("%A"))

    # Greetings
    hour = now.hour
    if hour < 12:
        greet = "Good Morning ☀️"
    elif hour < 18:
        greet = "Good Afternoon 🌤️"
    else:
        greet = "Good Evening 🌙"

    greet_label.config(text=greet)

    # update every 1 second
    root.after(1000, time)


#UI Interface

greet_label = tk.Label(root,
                       font=("Arial", 22, "bold"),
                       bg="#1e1e2f",
                       fg="white")
greet_label.pack(pady=5)


time_label = tk.Label(root,
                      font=("Consolas", 50, "bold"),
                      bg="#1e1e2f",
                      fg="#00FFCC")
time_label.pack(pady=10)


date_label = tk.Label(root,
                      font=("Arial", 20),
                      bg="#1e1e2f",
                      fg="white")
date_label.pack()


day_label = tk.Label(root,
                     font=("Arial", 20),
                     bg="#1e1e2f",
                     fg="white")
day_label.pack(pady=5)


# Button
toggle_btn = tk.Button(root,
                        text="Toggle 12/24 Hour Format",
                        font=("Arial", 12),
                        command=toggle_format)
toggle_btn.pack(pady=15)


# Smart Clock
time()

root.mainloop()