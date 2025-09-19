# Workout — Озвучка слов с переводом

Простой инструмент для автоматической озвучки слов из Excel-файла с переводом и сохранением в mp3.

## 📦 Структура проекта

Workout/ ├── interface.exe ← запуск интерфейса ├── workout.py ← логика озвучки ├── config.json ← настройки ├── input/ │ └── words.xlsx ← список слов (колонка "word") ├── output/ │ └── mp3/ ← сохраняются mp3-файлы ├── logs/ │ └── workout.log ← лог работы ├── status.txt ← статус перевода

Код


## 🚀 Запуск

1. Дважды щёлкните `interface.exe`
2. Нажмите кнопку `🔄 Озвучить`
3. Готовые mp3 появятся в `output/mp3/`
4. Статус перевода — в `status.txt`

## 📋 Формат Excel

Файл `input/words.xlsx` должен содержать колонку `word`:

| word       |
|------------|
| apple      |
| house      |
| computer   |

## ⚙️ Настройки

Файл `config.json`:

```json
{
  "input_excel": "input/words.xlsx",
  "output_folder": "output/mp3",
  "log_file": "logs/workout.log",
  "status_file": "status.txt",
  "source_lang": "en",
  "target_lang": "ru",
  "filename_template": "{index:03}_{word}_{translation}.mp3"
}

pip install pyinstaller
pyinstaller --onefile --windowed interface.py

📂 Полезные кнопки
📂 Открыть mp3 — открывает папку с озвучкой

📋 Статус — показывает статус перевода

🧹 Очистить статус — сбрасывает status.txt

## 🛠 Установка

```bash
pip install pyinstaller
pyinstaller --onefile --windowed interface.py


#### 2. **Добавить раздел “Требования”**
Например:

```markdown
## 📋 Требования

- Python 3.7+
- Интернет-соединение (для озвучки через gTTS)
- Установленные библиотеки: `gtts`, `googletrans`, `pandas`, `openpyxl`

## 📎 Скачать

[Архив проекта Workout](https://example.com/workout.zip)  
(или вставь ссылку на GitHub, если будет)

## 🖥 Интерфейс

- 🔄 Озвучить — запускает workout.py
- 📂 Открыть mp3 — открывает папку с озвучкой
- 📋 Статус — показывает статус перевода
- 🧹 Очистить статус — сбрасывает status.txt
