import os
import json
import tkinter as tk
from tkinter import messagebox
import subprocess
import pandas as pd

# Загрузка конфигурации
CONFIG_PATH = 'config.json'
DEFAULT_CONFIG = {
    "input_excel": "input/words.xlsx",
    "output_folder": "output/mp3",
    "log_file": "logs/workout.log",
    "status_file": "status.txt",
    "source_lang": "en",
    "target_lang": "ru",
    "filename_template": "{index:03}_{word}_{translation}.mp3"
}

if not os.path.exists(CONFIG_PATH):
    with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
        json.dump(DEFAULT_CONFIG, f, indent=4, ensure_ascii=False)

with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
    config = json.load(f)

# Создание нужных папок
os.makedirs("input", exist_ok=True)
os.makedirs(config["output_folder"], exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Создание пустых файлов
for path in [config["log_file"], config["status_file"]]:
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("")

# Проверка Excel
if not os.path.exists(config["input_excel"]):
    df = pd.DataFrame({"word": ["apple", "house", "computer"]})
    df.to_excel(config["input_excel"], index=False)

# Интерфейс
root = tk.Tk()
root.title("Workout Озвучка")
root.geometry("300x220")

def run_workout():
    try:
        subprocess.run(["python", "workout.py"], check=True)
        messagebox.showinfo("Готово", "Озвучка завершена!")
    except subprocess.CalledProcessError:
        messagebox.showerror("Ошибка", "Не удалось запустить workout.py")

def open_mp3_folder():
    path = os.path.abspath(config["output_folder"])
    os.startfile(path)

def open_status():
    os.startfile(config["status_file"])

def clear_status():
    with open(config["status_file"], "w", encoding="utf-8") as f:
        f.write("")
    messagebox.showinfo("Статус очищен", "Файл status.txt очищен.")

tk.Button(root, text="🔄 Озвучить", command=run_workout, width=25).pack(pady=10)
tk.Button(root, text="📂 Открыть mp3", command=open_mp3_folder, width=25).pack(pady=5)
tk.Button(root, text="📋 Статус", command=open_status, width=25).pack(pady=5)
tk.Button(root, text="🧹 Очистить статус", command=clear_status, width=25).pack(pady=5)

root.mainloop()
