
import tkinter as tk
from tkinter import messagebox
from urllib.request import urlopen


# Function to get weather
def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    try:
        # Fetch weather information
        url = f"https://wttr.in/{city}?format=%C+%t+Humidity:%h+Wind:%w"
        data = urlopen(url)
        weather = data.read().decode("utf-8")

        result.config(text=f"Weather in {city}\n\n{weather}")

    except Exception:
        messagebox.showerror("Error", "Unable to fetch weather.\nCheck your Internet connection.")


#  GUI

root = tk.Tk()
root.title("Weather App")
root.geometry("450x350")
root.configure(bg="#87CEEB")

# Title
title = tk.Label(
    root,
    text="🌦 Weather App",
    font=("Arial", 20, "bold"),
    bg="#87CEEB",
    fg="darkblue"
)
title.pack(pady=15)

# City Label
city_label = tk.Label(
    root,
    text="Enter City Name",
    font=("Arial", 12),
    bg="#87CEEB"
)
city_label.pack()

# Entry Box
city_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25
)
city_entry.pack(pady=10)

# Button
search_btn = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    command=get_weather
)
search_btn.pack(pady=10)

# Result Label
result = tk.Label(
    root,
    text="Weather information will appear here.",
    font=("Arial", 12),
    bg="white",
    width=40,
    height=8,
    relief="solid",
    wraplength=350,
    justify="left"
)
result.pack(pady=20)

# Run the GUI
root.mainloop()