import tkinter as tk
from tkinter import messagebox
import requests
import json
import os

FAV_FILE = "favorites.json"

def load_favorites():
    if os.path.exists(FAV_FILE):
        with open(FAV_FILE, "r") as f:
            return json.load(f)
    return []

def save_favorites():
    with open(FAV_FILE, "w") as f:
        json.dump(favorites, f, indent=4)

def search_user():
    username = entry.get().strip()

    if not username:
        messagebox.showerror("Ошибка", "Поле поиска не должно быть пустым")
        return

    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    listbox.delete(0, tk.END)

    if response.status_code == 200:
        data = response.json()
        info = f"{data['login']} | {data['html_url']}"
        listbox.insert(tk.END, info)
    else:
        listbox.insert(tk.END, "Пользователь не найден")

def add_to_favorites():
    selection = listbox.get(tk.ACTIVE)
    if selection and selection not in favorites:
        favorites.append(selection)
        save_favorites()
        update_favorites()

def update_favorites():
    fav_listbox.delete(0, tk.END)
    for user in favorites:
        fav_listbox.insert(tk.END, user)

root = tk.Tk()
root.title("GitHub User Finder")
root.geometry("500x500")

favorites = load_favorites()

tk.Label(root, text="Введите имя пользователя GitHub:").pack()

entry = tk.Entry(root, width=40)
entry.pack()

tk.Button(root, text="Поиск", command=search_user).pack(pady=5)

listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True)

tk.Button(root, text="Добавить в избранное", command=add_to_favorites).pack(pady=5)

tk.Label(root, text="Избранное:").pack()

fav_listbox = tk.Listbox(root)
fav_listbox.pack(fill="both", expand=True)

update_favorites()

root.mainloop()
