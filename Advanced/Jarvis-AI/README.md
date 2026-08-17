# JARVIS AI

A Python voice assistant project combining speech recognition, AI responses, text-to-speech, web actions, and image generation.

## Features

- Voice input with Google Speech Recognition
- Windows SAPI / pyttsx3 text-to-speech
- Groq-powered AI responses
- Wake-word mode
- Web search and website opening
- YouTube search
- Image generation through Pollinations AI
- Basic Windows actions such as Camera, Settings, File Explorer, and Recycle Bin
- Conversation history
- Interruptible narration

## Security

No API key or personal machine path is included in this repository.

Set your own Groq API key as an environment variable:

### Windows CMD

```cmd
setx GROQ_API_KEY "your_groq_api_key_here"
```

Close and reopen the terminal after setting it.

Do not commit your real API key. The repository `.gitignore` is configured to keep local environment files out of Git.

## Install

```bash
pip install -r requirements.txt
```

Then run:

```bash
python jarvis.py
```

## Note

The original project contained machine-specific application paths. Those have been removed from this GitHub version. Web services are opened in the default browser instead, so the project does not expose personal Windows paths.
