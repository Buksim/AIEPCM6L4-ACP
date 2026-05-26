# main.py

import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os

# =========================
# SPEECH RECOGNITION
# =========================

recognizer = sr.Recognizer()

with sr.Microphone() as source:

    print("Speak in English...")

    audio = recognizer.listen(source)

    text = recognizer.recognize_google(audio)

print("\nYou Said:")
print(text)

# =========================
# LANGUAGE SELECTION
# =========================

print("\nChoose Language:")
print("fr = French")
print("es = Spanish")
print("de = German")
print("it = Italian")

language = input("\nEnter language code: ")

# =========================
# TRANSLATION
# =========================

translator = Translator()

translated = translator.translate(text, dest=language)

translated_text = translated.text

print("\nTranslated Text:")
print(translated_text)

# =========================
# TEXT TO SPEECH
# =========================

voice = gTTS(text=translated_text, lang=language)

voice.save("translated.mp3")

os.system("start translated.mp3")