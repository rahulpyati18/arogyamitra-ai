"""
Voice input/output helpers using browser Web Speech API via Streamlit components.
"""
import streamlit as st
import streamlit.components.v1 as components


def voice_input_component(locale="en-IN", key="voice_input"):
    """
    Renders a mic button that uses the browser's SpeechRecognition API.
    On result, it writes the transcript into the URL query param 'voice_text'
    and reloads the page so Streamlit can pick it up.
    """
    html_code = f"""
    <div style="display:flex; align-items:center; gap:10px;">
        <button id="micBtn-{key}" style="
            background-color:#FF4B4B; color:white; border:none;
            border-radius:50%; width:56px; height:56px; font-size:24px;
            cursor:pointer; box-shadow:0 2px 6px rgba(0,0,0,0.2);">
            🎤
        </button>
        <span id="status-{key}" style="font-size:14px; color:#555;"></span>
    </div>
    <script>
    const btn = document.getElementById("micBtn-{key}");
    const status = document.getElementById("status-{key}");
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {{
        status.innerText = "Voice input not supported in this browser";
        btn.disabled = true;
    }} else {{
        const recognition = new SpeechRecognition();
        recognition.lang = "{locale}";
        recognition.interimResults = false;
        recognition.maxAlternatives = 1;

        btn.onclick = () => {{
            status.innerText = "🎙️ Listening...";
            recognition.start();
        }};

        recognition.onresult = (event) => {{
            const transcript = event.results[0][0].transcript;
            status.innerText = "Heard: " + transcript;
            const url = new URL(window.parent.location);
            url.searchParams.set("voice_text", transcript);
            url.searchParams.set("voice_ts", Date.now());
            window.parent.location.href = url.toString();
        }};

        recognition.onerror = (event) => {{
            status.innerText = "Error: " + event.error;
        }};

        recognition.onend = () => {{
            if (status.innerText === "🎙️ Listening...") {{
                status.innerText = "No speech detected. Try again.";
            }}
        }};
    }}
    </script>
    """
    components.html(html_code, height=70)


def voice_output_component(text, locale="en-IN", key="voice_output"):
    """
    Renders a speaker button that uses the browser's SpeechSynthesis API
    to read out the given text aloud.
    """
    # Escape text for safe embedding in JS string
    safe_text = (
        text.replace("\\", "\\\\")
        .replace("`", "'")
        .replace("\n", " ")
        .replace("\r", " ")
        .replace("</", "<\\/")
    )

    html_code = f"""
    <button id="speakBtn-{key}" style="
        background-color:#4CAF50; color:white; border:none;
        border-radius:20px; padding:8px 16px; font-size:14px;
        cursor:pointer; margin-top:6px;">
        🔊 Listen
    </button>
    <script>
    const speakBtn_{key} = document.getElementById("speakBtn-{key}");
    speakBtn_{key}.onclick = () => {{
        const utterance = new SpeechSynthesisUtterance(`{safe_text}`);
        utterance.lang = "{locale}";
        window.speechSynthesis.cancel();
        window.speechSynthesis.speak(utterance);
    }};
    </script>
    """
    components.html(html_code, height=50)
