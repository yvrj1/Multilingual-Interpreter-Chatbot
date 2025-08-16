import streamlit as st
from googletrans import Translator, LANGUAGES
import speech_recognition as sr
from gtts import gTTS
import pygame
import tempfile
import time
import os

translator = Translator()
recognizer = sr.Recognizer()

if "text" not in st.session_state:
    st.session_state.text = ""
if "lang_detected" not in st.session_state:
    st.session_state.lang_detected = ""
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""
if "target_lang" not in st.session_state:
    st.session_state.target_lang = "en"

def speak(text, lang):
    tts = gTTS(text=text, lang=lang)
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(temp_file.name)
    temp_path = temp_file.name
    temp_file.close()

    try:
        pygame.mixer.init()
        pygame.mixer.music.load(temp_path)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.quit()
    except Exception as e:
        raise e
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

st.title("🌐 EchoLingo: Multilingual Speech Translator")

if st.button("🎤 Speak Now"):
    with sr.Microphone() as source:
        st.info("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5)
            st.session_state.text = recognizer.recognize_google(audio)
            detected = translator.detect(st.session_state.text)
            st.session_state.lang_detected = detected.lang
            st.success(f"🗣️ You said: {st.session_state.text}")
            st.info(f"🧠 Detected Language: {LANGUAGES[st.session_state.lang_detected].title()}")
        except Exception as e:
            st.error(f"❌ Could not recognize speech: {e}")

target_lang_name = st.selectbox(
    "🌍 Choose target language",
    sorted([lang.title() for lang in LANGUAGES.values()])
)
lang_code_map = {v.title(): k for k, v in LANGUAGES.items()}
st.session_state.target_lang = lang_code_map[target_lang_name]

if st.button("🔁 Translate"):
    if st.session_state.text:
        translated = translator.translate(
            st.session_state.text,
            src=st.session_state.lang_detected,
            dest=st.session_state.target_lang
        )
        st.session_state.translated_text = translated.text
        st.success(f"📝 Translated Text: {translated.text}")
    else:
        st.warning("Please speak something first.")

if st.session_state.translated_text:
    if st.button("🔊 Play Translation"):
        try:
            speak(st.session_state.translated_text, st.session_state.target_lang)
        except Exception as e:
            st.error(f"❌ Could not speak: {e}")
