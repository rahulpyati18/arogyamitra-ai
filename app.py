import streamlit as st
from datetime import datetime
import urllib.parse

# Import custom modules
from db.database import (
    init_db, add_medication, get_medications, delete_medication,
    log_health_note, get_health_logs, record_reminder, get_medication_by_id
)
from utils.reminders import (
    check_reminders, format_medication_display, get_reminder_message,
    validate_medication_input
)
from agent.health_agent import get_agent
from utils.translations import t, LANGUAGES, SPEECH_LOCALES
from utils.voice import voice_input_component, voice_output_component

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="ArogyaMitra AI - Healthcare Companion",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
init_db()

# ==================== SESSION STATE ====================
if "reminder_shown" not in st.session_state:
    st.session_state.reminder_shown = set()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "lang" not in st.session_state:
    st.session_state.lang = "en"

if "sos_active" not in st.session_state:
    st.session_state.sos_active = False

# ==================== LANGUAGE SELECTOR (SIDEBAR) ====================
st.sidebar.markdown("### 🌐 " + t("select_language", st.session_state.lang))
lang_choice = st.sidebar.selectbox(
    t("select_language", st.session_state.lang),
    options=list(LANGUAGES.keys()),
    index=list(LANGUAGES.values()).index(st.session_state.lang),
    label_visibility="collapsed",
)
st.session_state.lang = LANGUAGES[lang_choice]
lang = st.session_state.lang
speech_locale = SPEECH_LOCALES.get(lang, "en-IN")

# ==================== MAIN TITLE ====================
st.markdown(f"# {t('app_title', lang)}")
st.markdown("---")

# ==================== EMERGENCY SOS BUTTON (always visible) ====================
sos_col1, sos_col2 = st.columns([4, 1])
with sos_col2:
    if st.button(t("sos_btn", lang), use_container_width=True, type="primary"):
        st.session_state.sos_active = True

if st.session_state.sos_active:
    st.error(t("sos_warning", lang), icon="🚨")
    st.info(t("sos_numbers", lang), icon="📞")
    if st.button("✖ " + ("Close" if lang == "en" else ("बंद करें" if lang == "hi" else "बंद करा"))):
        st.session_state.sos_active = False
        st.rerun()

st.markdown("---")

# ==================== SIDEBAR NAVIGATION ====================
st.sidebar.title(t("nav_title", lang))
page_labels = {
    "Dashboard": t("page_dashboard", lang),
    "Medications": t("page_medications", lang),
    "Health Logs": t("page_health_logs", lang),
    "AI Chatbot": t("page_chatbot", lang),
    "Nearby Hospitals": t("page_hospitals", lang),
    "About": t("page_about", lang),
}
page_key = st.sidebar.radio(
    t("nav_title", lang),
    list(page_labels.keys()),
    format_func=lambda k: page_labels[k],
    label_visibility="collapsed",
)
page = page_key

# Initialize agent
agent = get_agent()

# ==================== DASHBOARD PAGE ====================
if page == "Dashboard":
    st.markdown(f"## {t('dashboard_header', lang)}")

    col1, col2, col3 = st.columns(3)

    medications = get_medications()
    health_logs = get_health_logs()

    with col1:
        st.metric(t("active_medications", lang), len(medications))
    with col2:
        st.metric(t("health_logs_metric", lang), len(health_logs))
    with col3:
        st.metric(t("current_time", lang), datetime.now().strftime("%H:%M:%S"))

    st.markdown("---")

    # Medication reminders section
    st.markdown(f"### {t('medication_reminders', lang)}")

    if medications:
        due_medications = check_reminders(medications)

        if due_medications:
            for med in due_medications:
                med_id = med['id']
                if med_id not in st.session_state.reminder_shown:
                    st.warning(get_reminder_message(med), icon="⏰")
                    st.session_state.reminder_shown.add(med_id)
                    record_reminder(med_id)
        else:
            st.info(t("no_meds_due", lang))
    else:
        st.info(t("no_meds_scheduled", lang))

    st.markdown("---")

    # Recent activity
    st.markdown(f"### {t('recent_logs', lang)}")
    if health_logs:
        for log in health_logs[:5]:
            st.write(f"**{log['logged_at']}**: {log['user_note']}")
            if log['symptom']:
                st.write(f"  {t('symptom_label', lang)}: {log['symptom']}")
    else:
        st.info(t("no_logs_yet", lang))

# ==================== MEDICATIONS PAGE ====================
elif page == "Medications":
    st.markdown(f"## {t('med_header', lang)}")

    # Add medication form
    st.markdown(f"### {t('add_new_med', lang)}")
    col1, col2, col3 = st.columns(3)

    with col1:
        med_name = st.text_input(t("med_name", lang), placeholder=t("med_name_ph", lang))
    with col2:
        med_dosage = st.text_input(t("dosage", lang), placeholder=t("dosage_ph", lang))
    with col3:
        med_time = st.text_input(t("time_label", lang), placeholder=t("time_ph", lang))

    if st.button(t("add_med_btn", lang), use_container_width=True):
        is_valid, msg = validate_medication_input(med_name, med_dosage, med_time)
        if is_valid:
            add_medication(med_name, med_dosage, med_time)
            st.success(f"✅ {med_name} {t('med_added', lang)}")
            st.rerun()
        else:
            st.error(f"❌ {msg}")

    st.markdown("---")

    # Display medications
    st.markdown(f"### {t('current_meds', lang)}")
    medications = get_medications()

    if medications:
        for med in medications:
            col1, col2, col3 = st.columns([2, 2, 1])

            with col1:
                st.write(f"**{med['name']}** - {med['dosage']}")
            with col2:
                st.write(f"⏰ {med['time_scheduled']}")
            with col3:
                if st.button(t("delete_btn", lang), key=f"del_{med['id']}", use_container_width=True):
                    delete_medication(med['id'])
                    st.success(t("med_removed", lang))
                    st.rerun()
    else:
        st.info(t("no_meds_added", lang))

# ==================== HEALTH LOGS PAGE ====================
elif page == "Health Logs":
    st.markdown(f"## {t('logs_header', lang)}")

    col1, col2 = st.columns([2, 1])

    with col1:
        user_note = st.text_area(t("whats_on_mind", lang), placeholder=t("note_ph", lang))
    with col2:
        st.write(f"### {t('add_symptom', lang)}")
        symptom_options_map = {
            "en": ["None", "Headache", "Fever", "Cough", "Fatigue", "Other"],
            "hi": ["कोई नहीं", "सिरदर्द", "बुखार", "खांसी", "थकान", "अन्य"],
            "mr": ["काहीही नाही", "डोकेदुखी", "ताप", "खोकला", "थकवा", "इतर"],
        }
        symptom_options = symptom_options_map.get(lang, symptom_options_map["en"])
        symptom = st.selectbox(
            t("select_symptom", lang),
            symptom_options,
            label_visibility="collapsed"
        )

    if st.button(t("log_entry_btn", lang), use_container_width=True):
        if user_note.strip():
            symptom_to_log = symptom if symptom != symptom_options[0] else ""
            log_health_note(user_note, symptom_to_log)
            st.success(t("log_recorded", lang))
            st.rerun()
        else:
            st.error(t("enter_note_error", lang))

    st.markdown("---")
    st.markdown(f"### {t('health_history', lang)}")

    logs = get_health_logs()
    if logs:
        for log in logs:
            st.write(f"**{log['logged_at']}**")
            st.write(f"📌 {log['user_note']}")
            if log['symptom']:
                st.write(f"   {t('symptom_label', lang)}: {log['symptom']}")
            st.divider()
    else:
        st.info(t("no_logs_yet", lang))

# ==================== AI CHATBOT PAGE ====================
elif page == "AI Chatbot":
    st.markdown(f"## {t('chatbot_header', lang)}")
    st.info(t("chatbot_info", lang))

    # ---- Voice input: capture transcript from URL query params ----
    query_params = st.query_params
    voice_text = query_params.get("voice_text", None)
    voice_ts = query_params.get("voice_ts", None)

    if voice_text and voice_ts and st.session_state.get("last_voice_ts") != voice_ts:
        st.session_state.last_voice_ts = voice_ts
        st.session_state.chat_history.append({"role": "user", "content": voice_text})
        response = agent.get_health_advice(voice_text, lang=lang)
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        # Clear query params to avoid reprocessing
        st.query_params.clear()
        st.rerun()

    # Chat container for messages
    chat_container = st.container()

    # Voice input button
    st.markdown(f"**{t('voice_input', lang)}**")
    voice_input_component(locale=speech_locale, key="chat_voice")

    # Chat input at bottom
    user_input = st.chat_input(t("chat_input_ph", lang), key="chat_input")

    if user_input:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        response = agent.get_health_advice(user_input, lang=lang)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })

    # Display chat history in container
    with chat_container:
        for i, msg in enumerate(st.session_state.chat_history):
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                if msg["role"] == "assistant":
                    voice_output_component(msg["content"], locale=speech_locale, key=f"out_{i}")

    # Clear history button
    col1, col2 = st.columns([10, 1])
    with col2:
        if st.button(t("clear_btn", lang), use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

# ==================== NEARBY HOSPITALS PAGE ====================
elif page == "Nearby Hospitals":
    st.markdown(f"## {t('hospitals_header', lang)}")
    st.info(t("hospitals_info", lang))

    city = st.text_input(t("enter_city", lang), placeholder="e.g., Pune, Pimpri-Chinchwad")

    if st.button(t("search_btn", lang), use_container_width=True) or city:
        query = "hospitals near " + (city if city else "")
        maps_url = "https://www.google.com/maps/search/" + urllib.parse.quote(query)

        st.markdown("#### 🗺️ " + ("Map" if lang == "en" else ("मानचित्र" if lang == "hi" else "नकाशा")))
        st.markdown(f"[🔗 {('Open in Google Maps' if lang=='en' else ('गूगल मैप्स में खोलें' if lang=='hi' else 'गूगल मॅप्समध्ये उघडा'))}]({maps_url})")

        # Embed Google Maps (no API key needed for basic embed search)
        embed_query = urllib.parse.quote(query)
        map_html = f"""
        <iframe
            width="100%"
            height="450"
            frameborder="0"
            style="border:0; border-radius:8px;"
            src="https://maps.google.com/maps?q={embed_query}&t=&z=13&ie=UTF8&iwloc=&output=embed"
            allowfullscreen>
        </iframe>
        """
        st.markdown(map_html, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown(f"### {t('contact', lang)}")

        # Common emergency / helpline numbers (static, India-wide)
        helplines = [
            ("National Ambulance Service", "108"),
            ("Medical Helpline (COVID/General)", "104"),
            ("Disaster Management", "112"),
            ("Police", "100"),
            ("Women Helpline", "1091"),
        ]
        for name, number in helplines:
            st.write(f"📞 **{name}**: {number}")
    else:
        st.write("")

# ==================== ABOUT PAGE ====================
elif page == "About":
    st.markdown(f"## {t('about_header', lang)}")

    about_text = {
        "en": """
### ArogyaMitra AI - Healthcare Companion (MVP)

This is a demonstration app that combines:
- 💊 **Medication Tracking**: Schedule and track medications
- ⏰ **Smart Reminders**: Get alerts when it's time to take medication
- 📝 **Health Logs**: Keep records of symptoms and notes
- 🤖 **AI Assistant**: Ask general health questions in English, Hindi, or Marathi
- 🎤 **Voice Input/Output**: Speak your questions, hear the answers
- 📍 **Nearby Hospitals**: Find hospitals with map and contact numbers
- 🚑 **Emergency SOS**: Quick access to emergency numbers

### Important
⚠️ **This app provides general health information only.**
- Does NOT provide medical diagnosis
- Does NOT replace a doctor's advice
- Always consult a healthcare provider for serious concerns

### Tech Stack
- Frontend: Streamlit
- Backend: Python
- Database: SQLite
- AI: Custom multilingual rule-based agent + optional LangChain/OpenAI
- Voice: Browser Web Speech API

**Version 2.0** - Built for Agentic AI Hackathon 2026
""",
        "hi": """
### आरोग्यमित्र AI - स्वास्थ्य सहायक (MVP)

यह एक डेमो ऐप है जिसमें शामिल है:
- 💊 **दवा ट्रैकिंग**: दवाइयों का शेड्यूल और ट्रैकिंग
- ⏰ **स्मार्ट रिमाइंडर**: दवा लेने का समय होने पर सूचना
- 📝 **स्वास्थ्य रिकॉर्ड**: लक्षणों और नोट्स का रिकॉर्ड
- 🤖 **AI सहायक**: अंग्रेज़ी, हिंदी या मराठी में स्वास्थ्य प्रश्न पूछें
- 🎤 **वॉइस इनपुट/आउटपुट**: बोलकर प्रश्न पूछें, उत्तर सुनें
- 📍 **नज़दीकी अस्पताल**: मानचित्र और संपर्क नंबरों के साथ अस्पताल खोजें
- 🚑 **आपातकालीन SOS**: आपातकालीन नंबरों तक तुरंत पहुंच

### महत्वपूर्ण
⚠️ **यह ऐप केवल सामान्य स्वास्थ्य जानकारी प्रदान करता है।**
- यह चिकित्सा निदान प्रदान नहीं करता
- यह डॉक्टर की सलाह का विकल्प नहीं है
- गंभीर समस्याओं के लिए हमेशा डॉक्टर से सलाह लें

**संस्करण 2.0** - Agentic AI हैकाथॉन 2026 के लिए निर्मित
""",
        "mr": """
### आरोग्यमित्र AI - आरोग्य सहाय्यक (MVP)

हे एक डेमो अॅप आहे ज्यामध्ये समाविष्ट आहे:
- 💊 **औषध ट्रॅकिंग**: औषधांचे वेळापत्रक आणि ट्रॅकिंग
- ⏰ **स्मार्ट स्मरणपत्रे**: औषध घेण्याची वेळ झाल्यावर सूचना
- 📝 **आरोग्य नोंदी**: लक्षणे आणि नोंदींचा रेकॉर्ड
- 🤖 **AI सहाय्यक**: इंग्रजी, हिंदी किंवा मराठीत आरोग्य प्रश्न विचारा
- 🎤 **व्हॉइस इनपुट/आउटपुट**: बोलून प्रश्न विचारा, उत्तर ऐका
- 📍 **जवळची रुग्णालये**: नकाशा आणि संपर्क क्रमांकांसह रुग्णालये शोधा
- 🚑 **आपत्कालीन SOS**: आपत्कालीन क्रमांकांपर्यंत त्वरित प्रवेश

### महत्त्वाचे
⚠️ **हे अॅप केवळ सामान्य आरोग्य माहिती देते.**
- हे वैद्यकीय निदान देत नाही
- हे डॉक्टरांच्या सल्ल्याला पर्याय नाही
- गंभीर समस्यांसाठी नेहमी डॉक्टरांचा सल्ला घ्या

**आवृत्ती 2.0** - Agentic AI हॅकाथॉन 2026 साठी तयार
""",
    }

    st.markdown(about_text.get(lang, about_text["en"]))

# Footer
st.markdown("---")
st.markdown(
    f"<p style='text-align: center; color: gray;'>{t('footer', lang)}</p>",
    unsafe_allow_html=True
)
