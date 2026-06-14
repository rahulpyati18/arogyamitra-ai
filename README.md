# 🏥 ArogyaMitra AI - Healthcare Companion

An agentic AI healthcare assistant with **multilingual support (English, Hindi, Marathi)**.

## ✨ Features

- 🌐 **Multi-language UI** - Full English / हिंदी / मराठी interface, switchable instantly
- 🤖 **AI Health Chatbot** - Answers health questions in the selected language
- 🎤 **Voice Input** - Speak your questions (browser speech recognition)
- 🔊 **Voice Output** - AI replies are read aloud (text-to-speech)
- 📍 **Nearby Hospitals** - Search hospitals on an embedded map by city/area
- 📞 **Emergency Helpline Numbers** - Ambulance, Police, Disaster, Women Helpline
- 🚑 **Emergency SOS Button** - One-tap access to emergency info
- 💊 **Medication Tracker** - Add medications with dosage & schedule, get reminders
- 📝 **Health Logs** - Record symptoms and notes over time
- 📊 **Dashboard** - Quick overview of medications, logs, and reminders

## 🚀 Running Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal. Select your language from the sidebar dropdown — the entire UI and AI chatbot will respond in that language.

## 🗂️ Project Structure

```
app.py                  # Main Streamlit app (all pages, language switcher, SOS)
agent/health_agent.py   # Multilingual rule-based + optional LLM health agent
db/database.py          # SQLite database layer (medications, logs, reminders)
utils/translations.py   # UI translation dictionary (en/hi/mr)
utils/reminders.py      # Reminder logic & validation
utils/voice.py          # Browser-based voice input/output components
data/health.db          # SQLite database file
```

## 🌐 Language Support

Use the **Select Language** dropdown in the sidebar to switch between:
- English
- हिंदी (Hindi)
- मराठी (Marathi)

All pages, buttons, labels, and the AI chatbot adapt to the chosen language.

## 🎤 Voice Features

- Click the 🎤 mic button on the AI Chatbot page to speak your question (uses your browser's microphone and Web Speech API — works best on Chrome/Edge).
- Click 🔊 **Listen** below any AI response to hear it read aloud in the selected language.

## 🚑 Emergency SOS

The red **SOS** button at the top of every page instantly shows emergency helpline numbers:
- Ambulance: 108
- Police: 100
- Disaster Management: 112
- Women Helpline: 1091

## ⚠️ Disclaimer

This app provides **general health information only**. It does NOT provide medical diagnosis and does NOT replace professional medical advice. Always consult a qualified healthcare provider for medical concerns.

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **Database**: SQLite
- **AI**: Custom multilingual rule-based agent (optionally extendable with LangChain + OpenAI)
- **Voice**: Browser Web Speech API (SpeechRecognition & SpeechSynthesis)

---
Built for **Agentic AI Hackathon 2026** 🚀
