from gtts import gTTS
import os

words = [
    ("apple", "яблоко"),
    ("house", "дом"),
    ("computer", "компьютер"),
    ("book", "книга"),
    ("table", "стол"),
    ("window", "окно"),
    ("chair", "стул"),
    ("school", "школа"),
    ("family", "семья"),
    ("music", "музыка")
]

os.makedirs("output/mp3", exist_ok=True)

for i, (word, translation) in enumerate(words, start=1):
    text = f"{word} — {translation}"
    tts = gTTS(text=text, lang="ru")
    filename = f"output/mp3/{i:03}_{word}_{translation}.mp3"
    tts.save(filename)
    print(f"Создан: {filename}")
