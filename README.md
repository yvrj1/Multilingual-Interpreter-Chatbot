# Multilingual-Interpreter-Chatbot

## 📌 Project Overview
The **Multilingual Interpreter Bot** is an interactive application that allows users to speak in any language, 
automatically detects the spoken language, translates it into a selected target language, and plays back the translated 
speech using text-to-speech. It also provides a text-based interface for displaying the original and translated text.

This project is useful for real-time multilingual communication and can serve as a foundation for applications in 
education, tourism, customer service, and accessibility tools.

---

## 🚀 Features
- Speech-to-Text using **SpeechRecognition**
- Automatic language detection
- Text translation using **Google Translate API (googletrans library)**
- Text-to-Speech conversion with **gTTS**
- Audio playback with **pygame**
- User-friendly interface built with **Streamlit**
- Option to select the target language for translation
- Displays both original and translated text in real-time

---

## 🛠️ Technologies Used
- **Python 3.11+**
- **Streamlit** – UI framework
- **SpeechRecognition** – Speech-to-text conversion
- **googletrans** – Language detection & translation
- **gTTS** – Text-to-speech
- **pygame** – Audio playback

---

## ⚙️ Installation & Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/multilingual-interpreter-bot.git
   cd multilingual-interpreter-bot
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

---

## 📂 Project Structure
```
multilingual-interpreter-bot/
│── app.py                 # Main application script
│── requirements.txt       # Required Python libraries
│── README.md              # Documentation file
│── diagrams/              # UML, Flowcharts, DFDs, etc.
│── assets/                # (Optional) Images, audio, logos
```

---

## 🎯 How It Works
1. User speaks into the microphone.
2. SpeechRecognition captures and converts speech to text.
3. The detected language is identified automatically.
4. User selects a target language for translation.
5. Text is translated using **googletrans**.
6. Translated text is converted into speech using **gTTS**.
7. **pygame** plays back the translated audio.
8. Both the original and translated text are displayed in the UI.
