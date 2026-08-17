import os
import sys
import re
import datetime
import webbrowser
import threading
import urllib.parse

try:
    from groq import Groq
except ImportError:
    print("[ERROR] Run: pip install groq")
    sys.exit(1)

try:
    import win32com.client
    _speaker = win32com.client.Dispatch("SAPI.SpVoice")
    _speaker.Rate = 1
    _speaker.Volume = 100
    TTS_MODE = "sapi"
except Exception:
    _speaker = None
    try:
        import pyttsx3
        _px3 = pyttsx3.init()
        _px3.setProperty("rate", 160)
        _px3.setProperty("volume", 1.0)
        TTS_MODE = "pyttsx3"
    except Exception:
        _px3 = None
        TTS_MODE = "none"

TTS_OK = TTS_MODE != "none"

try:
    import speech_recognition as sr
    _rec = sr.Recognizer()
    _rec.pause_threshold = 1.0
    _rec.energy_threshold = 300
    MIC_OK = True
except Exception:
    _rec = None
    MIC_OK = False

API_KEY = os.environ.get("GROQ_API_KEY", "")
if not API_KEY:
    print("\n[ERROR] GROQ_API_KEY not set.")
    print("  1. Get free key → https://console.groq.com")
    print("  2. Run: setx GROQ_API_KEY \"gsk_your_key\"")
    print("  3. Close CMD and reopen, then run: jarvis\n")
    sys.exit(1)

client = Groq(api_key=API_KEY)

HISTORY = []
MAX_HISTORY = 16
STOP_NARRATION = threading.Event()

SITE_MAP = {
    "gmail":        "https://mail.google.com",
    "google mail":  "https://mail.google.com",
    "google":       "https://www.google.com",
    "google drive": "https://drive.google.com",
    "drive":        "https://drive.google.com",
    "google docs":  "https://docs.google.com",
    "docs":         "https://docs.google.com",
    "google sheets":"https://sheets.google.com",
    "sheets":       "https://sheets.google.com",
    "google meet":  "https://meet.google.com",
    "meet":         "https://meet.google.com",
    "google maps":  "https://maps.google.com",
    "maps":         "https://maps.google.com",
    "github":       "https://github.com",
    "whatsapp":     "whatsapp://",
    "instagram":    "https://www.instagram.com",
    "facebook":     "https://www.facebook.com",
    "twitter":      "https://www.twitter.com",
    "x":            "https://www.x.com",
    "reddit":       "https://www.reddit.com",
    "netflix":      "https://www.netflix.com",
    "amazon":       "https://www.amazon.in",
    "flipkart":     "https://www.flipkart.com",
    "linkedin":     "https://www.linkedin.com",
    "stackoverflow":"https://stackoverflow.com",
    "stack overflow":"https://stackoverflow.com",
    "wikipedia":    "https://www.wikipedia.org",
    "chatgpt":      "https://chat.openai.com",
    "openai":       "https://chat.openai.com",
    "notion":       "https://www.notion.so",
    "canva":        "https://www.canva.com",
    "figma":        "https://www.figma.com",
    "replit":       "https://replit.com",
    "groq":         "https://console.groq.com",
}

SYSTEM = {
    "role": "system",
    "content": (
        "You are JARVIS, a general-purpose AI assistant. "
        "You are neutral and helpful. Not Iron Man themed. "
        "Never mention Tony Stark, Iron Man, or Marvel unless the user asks.\n\n"

        "STRICT RULES — output ONLY the token, no extra words:\n"
        "- User wants to play/hear music or a song → YOUTUBE:<song or artist>\n"
        "- User wants to open/visit/go to any website → OPEN_URL:<site name or full url>\n"
        "- User wants to search/google/look up something → SEARCH:<query>\n"
        "- User wants to generate/create/make an image/picture/photo/art → IMAGINE:<detailed image description>\n"
        "Output ONLY the token. Nothing else. No explanations.\n\n"

        "NARRATION: For story/news/poem/joke/explanation → write a FULL detailed flowing response in paragraphs.\n\n"
        "Everything else: reply in 1-3 sentences.\n"
        "Today: " + datetime.date.today().strftime("%A, %d %B %Y")
    )
}

NARRATION_TRIGGERS = [
    "story", "tell me", "narrate", "news", "headline",
    "poem", "joke", "explain", "describe", "summarize",
    "what happened", "essay", "paragraph", "write", "give me"
]

STOP_WORDS = [
    "stop", "pause", "enough", "shut up",
    "quiet", "cancel", "that's enough", "stop reading"
]

def is_narration(q):
    return any(t in q.lower() for t in NARRATION_TRIGGERS)

def generate_image(prompt):
    speak("Generating your image. One moment.")
    encoded = urllib.parse.quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{encoded}?width=1024&height=1024&nologo=true"
    webbrowser.open(url)
    return f"Image generated for: {prompt}. Opening in your browser."

def open_site(name_or_url):
    import subprocess
    key = name_or_url.lower().strip()

    for site_name, url in SITE_MAP.items():
        if site_name in key:

            if "://" in url and not url.startswith("http"):
                subprocess.Popen(f"start {url}", shell=True)
            else:
                webbrowser.open(url)
            return f"Opening {site_name}"

    if not key.startswith("http"):
        key = "https://" + key
    webbrowser.open(key)
    domain = key.replace("https://","").replace("http://","").split("/")[0]
    return f"Opening {domain}"

def _say(sentence):
    if TTS_MODE == "sapi" and _speaker:
        try:
            _speaker.Speak(sentence)
        except Exception as e:
            print(f"[TTS] {e}")
    elif TTS_MODE == "pyttsx3" and _px3:
        try:
            _px3.say(sentence)
            _px3.runAndWait()
        except Exception as e:
            print(f"[TTS] {e}")

def _listen_for_stop():
    if not MIC_OK:
        return
    r = sr.Recognizer()
    r.energy_threshold = 300
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.3)
            try:
                audio = r.listen(source, timeout=4, phrase_time_limit=4)
                text = r.recognize_google(audio, language="en-in").lower()
                print(f"[heard]: {text}")
                if any(w in text for w in STOP_WORDS):
                    STOP_NARRATION.set()
            except Exception:
                pass
    except Exception:
        pass

def speak(text, interruptible=False):
    clean = text.strip()
    for prefix in ("OPEN_URL:", "SEARCH:", "YOUTUBE:", "IMAGINE:"):
        if clean.startswith(prefix):
            clean = clean[len(prefix):].strip()

    print(f"\nJARVIS: {clean}\n")

    if not TTS_OK:
        return

    sentences = re.split(r'(?<=[.!?])\s+', clean)
    sentences = [s.strip() for s in sentences if s.strip()]
    if not sentences:
        return

    if not interruptible or not MIC_OK:
        for sentence in sentences:
            _say(sentence)
        return

    STOP_NARRATION.clear()
    print("[Say 'stop' anytime to interrupt]\n")

    for i, sentence in enumerate(sentences):
        if STOP_NARRATION.is_set():
            _say("Okay, stopping.")
            print("\nJARVIS: Okay, stopping.\n")
            break
        _say(sentence)
        if i % 2 == 0:
            t = threading.Thread(target=_listen_for_stop, daemon=True)
            t.start()

    STOP_NARRATION.clear()

def listen():
    if not MIC_OK:
        try:
            return input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            return "exit"

    with sr.Microphone() as source:
        print("Listening...")
        _rec.adjust_for_ambient_noise(source, duration=0.4)
        try:
            audio = _rec.listen(source, timeout=6, phrase_time_limit=12)
        except sr.WaitTimeoutError:
            return ""

    try:
        query = _rec.recognize_google(audio, language="en-in")
        print(f"You: {query}")
        return query.strip()
    except sr.UnknownValueError:
        print("[JARVIS] Didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service down. Using keyboard.")
        try:
            return input("You (keyboard): ").strip()
        except (EOFError, KeyboardInterrupt):
            return "exit"

def fast_command(query):
    q = query.lower().strip()

    if any(w in q for w in ["exit", "bye", "quit", "shutdown", "goodbye"]):
        speak("Shutting down. Goodbye.")
        sys.exit(0)

    if "time" in q and len(q) < 20:
        return datetime.datetime.now().strftime("It is %I:%M %p.")

    if ("date" in q or "today" in q) and len(q) < 20:
        return datetime.date.today().strftime("Today is %A, %d %B %Y.")

    import subprocess

    WEB_APP_ALIASES = {
        "youtube": "https://www.youtube.com",
        "spotify": "https://open.spotify.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "gemini": "https://gemini.google.com",
        "google": "https://www.google.com",
        "gmail": "https://mail.google.com",
        "google drive": "https://drive.google.com",
        "google docs": "https://docs.google.com",
        "google sheets": "https://sheets.google.com",
        "google meet": "https://meet.google.com",
        "maps": "https://maps.google.com",
        "instagram": "https://www.instagram.com",
        "facebook": "https://www.facebook.com",
        "reddit": "https://www.reddit.com",
        "netflix": "https://www.netflix.com",
        "amazon": "https://www.amazon.in",
        "flipkart": "https://www.flipkart.com",
        "linkedin": "https://www.linkedin.com",
        "stackoverflow": "https://stackoverflow.com",
        "wikipedia": "https://www.wikipedia.org",
        "notion": "https://www.notion.so",
        "canva": "https://www.canva.com",
        "figma": "https://www.figma.com",
        "replit": "https://replit.com",
        "suno": "https://suno.com",
    }

    for app_name, url in WEB_APP_ALIASES.items():
        if app_name in q and any(word in q for word in ("open", "launch", "go to")):
            webbrowser.open(url)
            return f"Opening {app_name}."

    if any(p in q for p in ["open camera", "launch camera", "start camera", "camera"]):
        try:
            import subprocess
            subprocess.Popen("start microsoft.windows.camera:", shell=True)
            return "Opening camera."
        except Exception as e:
            return f"Could not open camera: {e}"

    if any(p in q for p in ["open settings", "launch settings", "settings"]):
        try:
            import subprocess
            subprocess.Popen("start ms-settings:", shell=True)
            return "Opening settings."
        except Exception as e:
            return f"Could not open settings: {e}"

    if any(p in q for p in ["open file explorer", "file explorer", "open explorer", "open files", "open my files"]):
        try:
            import subprocess
            subprocess.Popen("explorer.exe", shell=True)
            return "Opening file explorer."
        except Exception as e:
            return f"Could not open file explorer: {e}"

    if any(p in q for p in ["open recycle bin", "recycle bin", "trash", "open trash"]):
        try:
            import subprocess
            subprocess.Popen("explorer.exe shell:RecycleBinFolder", shell=True)
            return "Opening recycle bin."
        except Exception as e:
            return f"Could not open recycle bin: {e}"

    for site in SITE_MAP:
        if f"open {site}" in q or f"go to {site}" in q or f"launch {site}" in q:
            result = open_site(site)
            return result

    return None

def execute_action(reply):
    r = reply.strip()

    if r.startswith("OPEN_URL:"):
        return open_site(r[9:].strip())

    if r.startswith("SEARCH:"):
        q = r[7:].strip()
        webbrowser.open("https://www.google.com/search?q=" + q.replace(" ", "+"))
        return f"Searching for {q}"

    if r.startswith("YOUTUBE:"):
        q = r[8:].strip()
        webbrowser.open("https://www.youtube.com/results?search_query=" + q.replace(" ", "+"))
        return f"Opening YouTube for {q}"

    if r.startswith("IMAGINE:"):
        prompt = r[8:].strip()
        return generate_image(prompt)

    return r

def ask_ai(user_input):
    global HISTORY

    HISTORY.append({"role": "user", "content": user_input})
    if len(HISTORY) > MAX_HISTORY:
        HISTORY = HISTORY[-MAX_HISTORY:]

    tokens = 1024 if is_narration(user_input) else 280

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            max_tokens=tokens,
            temperature=0.7,
            messages=[SYSTEM] + HISTORY,
        )
        reply = response.choices[0].message.content.strip()

    except Exception as e:
        err = str(e)
        if "rate_limit" in err.lower():
            reply = "Rate limit hit. Please wait a moment."
        elif "authentication" in err.lower():
            reply = "Invalid Groq credentials. Check your GROQ_API_KEY."
        elif "connection" in err.lower():
            reply = "No internet connection."
        else:
            reply = f"Error: {err[:80]}"

    HISTORY.append({"role": "assistant", "content": reply})
    return reply, is_narration(user_input)

WAKE_WORDS = ["jarvis", "hey jarvis", "ok jarvis", "jarvis activate", "activate jarvis"]
SLEEP_WORDS = ["jarvis sleep", "go to sleep", "sleep jarvis", "goodbye jarvis"]

def listen_for_wake_word():
    if not MIC_OK:
        input("Press Enter to activate JARVIS: ")
        return True

    r = sr.Recognizer()
    r.energy_threshold = 250
    r.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.3)
        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=4)
            text = r.recognize_google(audio, language="en-in").lower()
            print(f"[passive]: {text}")
            if any(w in text for w in WAKE_WORDS):
                return True
            if any(w in text for w in SLEEP_WORDS):
                return None
        except Exception:
            pass
    return False

def main():
    print("=" * 56)
    print("  J.A.R.V.I.S  —  Free AI Voice Assistant")
    print(f"  Input     : {'VOICE' if MIC_OK else 'KEYBOARD'}")
    tts_label = "Windows SAPI" if TTS_MODE=="sapi" else ("pyttsx3" if TTS_MODE=="pyttsx3" else "OFF")
    print(f"  Voice     : {tts_label}")
    print("  AI        : Groq → Llama 3.1 (Free)")
    print("  Images    : Pollinations AI (Free)")
    print("  Wake word : 'Jarvis' or 'Hey Jarvis'")
    print("  Sleep     : 'Jarvis sleep'")
    print("  Stop story: say 'stop' while reading")
    print("  Quit      : say 'bye' or 'exit'")
    print("=" * 56)
    print()
    print("Waiting for wake word... (say 'Jarvis')")

    ACTIVE = False

    while True:
        if not ACTIVE:

            result = listen_for_wake_word()
            if result is True:
                ACTIVE = True
                speak("Yes sir, I am listening.")

            continue

        print("Listening...")
        query = listen()

        if not query:
            continue

        if any(w in query.lower() for w in SLEEP_WORDS):
            speak("Going to sleep. Say Jarvis to wake me.")
            ACTIVE = False
            print("[JARVIS] Sleeping...")
            continue

        if any(w in query.lower() for w in ["exit", "bye", "quit", "shutdown", "goodbye"]):
            speak("Shutting down. Goodbye.")
            break

        fast = fast_command(query)
        if fast:
            speak(fast)
            continue

        speak("On it.")
        reply_text, narration = ask_ai(query)
        processed = execute_action(reply_text)
        speak(processed, interruptible=narration)

if __name__ == "__main__":
    main()
