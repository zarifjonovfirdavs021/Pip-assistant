# Pip — Windows Desktop Voice Assistant

A lightweight, Python-based voice assistant for Windows that runs smoothly in the background (`.pyw` compatible) and helps with everyday tasks, system monitoring, and quick web actions.

## Features
- **Wake-Word Detection:** Activates when you say `"Pip"`.
- **System Monitoring:** Reports real-time CPU, RAM, and battery status using `psutil`.
- **Weather Updates:** Fetches live weather data without requiring an API key.
- **Quick Web Actions:** Opens YouTube, Google, and GitHub via voice commands.
- **Offline Speech Synthesis:** Uses Windows SAPI (`comtypes.client`) for fast, native voice responses.
- **Background Logging:** Saves errors and command history to `pip_assistant.log`.

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/zarifjonovfirdavs021/pip-voice-assistant.git](https://github.com/zarifjonovfirdavs021/pip-voice-assistant.git)
   cd pip-voice-assistant
