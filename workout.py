import os
import json
import pandas as pd
from gtts import gTTS
from datetime import datetime
import socket
from googletrans import Translator

# Проверка интернета
def check_internet():
    try:
        socket.create_connection(("www.google.com", 80), timeout=5)
        return True
    except OSError:
        return False

# Загрузка конфигурации
config_path = 'config.json'
if not os.path.exists(config_path):
    print("❌ Не найден config.json")
    exit()

with open(config_path, 'r', encoding='utf-8') as f:
    config = json.load(f)

excel_path = config.get('input_excel', 'input/words.xlsx')
output_dir = config.get('output_folder', 'output/mp3')
source_lang = config.get('source_lang', 'en')
target_lang = config.get('target_lang', 'ru')
filename_template = config.get('filename_template', '{index:03}_{word}_{translation}.mp3')

# Создание папок
os.makedirs('input', exist_ok=True)
os.makedirs(output_dir, exist_ok=True)
os.makedirs('logs', exist_ok=True)

# Создание пустых файлов
for filename in ['status.txt', 'logs/workout.log']:
    if not os.path.exists(filename):
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("")

# Логирование
log_path = 'logs/workout.log'
def log(msg):
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(f"[{datetime.now()}] {msg}\n")
    print(msg)

# Проверка Excel
if not os.path.exists(excel_path):
    log("❌ Файл Excel не найден. Создаю шаблон...")
    df = pd.DataFrame({"word": ["apple", "house", "computer"]})
    df.to_excel(excel_path, index=False)
else:
    try:
        df = pd.read_excel(excel_path)
    except Exception as e:
        log(f"Ошибка загрузки Excel: {e}")
        exit()

# Проверка колонок
if 'word' not in df.columns:
    log("❌ Файл должен содержать колонку 'word'")
    exit()

# Проверка интернета
if not check_internet():
    log("❌ Нет подключения к интернету. Озвучка невозможна.")
    exit()

# Перевод и озвучка
translator = Translator()
status_lines = []

for i, row in df.iterrows():
    word = str(row['word']).strip()
    if not word:
        continue

    try:
        translation = translator.translate(word, src=source_lang, dest=target_lang).text
        filename = filename_template.format(index=i+1, word=word, translation=translation)
        filepath = os.path.join(output_dir, filename)

        if os.path.exists(filepath):
            log(f"Пропущено (уже существует): {filename}")
            continue

        tts = gTTS(text=translation, lang=target_lang)
        tts.save(filepath)
        log(f"Сохранено: {filename}")
        status_lines.append(f"{word} → {translation} ✅")

    except Exception as e:
        log(f"Ошибка при обработке '{word}': {e}")
        status_lines.append(f"{word} → ❌ {e}")

# Финальный статус
with open('status.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(status_lines))
log("✅ Готово. Статус записан в status.txt")
