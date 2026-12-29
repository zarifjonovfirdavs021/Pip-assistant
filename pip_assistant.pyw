import datetime
import logging
import sys
import webbrowser
import comtypes.client
import psutil
import requests
import speech_recognition as sr

logging.basicConfig(
    filename="pip_assistant.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class PipAssistant:
    def __init__(self, wake_word="pip", language="en-US"):
        self.wake_word = wake_word.lower()
        self.language = language
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True

        self.speaker = comtypes.client.CreateObject("SAPI.SpVoice")
        self.is_running = True

    def speak(self, text: str):
        logging.info(f"Pip: {text}")
        print(f"Pip: {text}")
        try:
            self.speaker.Speak(text)
        except Exception as e:
            logging.error(f"Ovoz chiqarishda xato: {e}")

    def listen(self, timeout=5, phrase_time_limit=7) -> str:
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Tinglanmoqda...")
                audio = self.recognizer.listen(
                    source, timeout=timeout, phrase_time_limit=phrase_time_limit
                )
            command = self.recognizer.recognize_google(
                audio, language=self.language
            ).lower()
            logging.info(f"Foydalanuvchi: {command}")
            print(f"Siz: {command}")
            return command
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            logging.error(f"Internet/Google Speech API xatosi: {e}")
            self.speak("Internet connection is required for speech recognition.")
            return ""
        except Exception as e:
            logging.error(f"Mikrofon xatosi: {e}")
            return ""

    def get_system_status(self) -> str:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        battery = psutil.sensors_battery()

        status = f"CPU usage is {cpu} percent. RAM usage is {ram} percent."
        if battery:
            charging = "charging" if battery.power_plugged else "not charging"
            status += f" Battery is at {battery.percent} percent and {charging}."
        return status

    def get_weather(self, city="Samarkand") -> str:
        try:
            url = f"https://wttr.in/{city}?format=3"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return f"Current weather: {response.text.strip()}"
            return "Sorry, I could not fetch the weather right now."
        except Exception as e:
            logging.error(f"Ob-havo xatosi: {e}")
            return "Unable to connect to the weather service."

    def execute_command(self, command: str):
        if not command:
            return

        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {now}.")

        elif "date" in command:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today is {today}.")

        elif "system" in command or "status" in command or "battery" in command:
            status = self.get_system_status()
            self.speak(status)

        elif "weather" in command:
            weather = self.get_weather()
            self.speak(weather)

        elif "open youtube" in command:
            self.speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            self.speak("Opening Google.")
            webbrowser.open("https://www.google.com")

        elif "open github" in command:
            self.speak("Opening GitHub.")
            webbrowser.open("https://github.com")

        elif "sleep" in command or "stop" in command or "exit" in command:
            self.speak("Shutting down. Goodbye!")
            self.is_running = False

        else:
            self.speak("Sorry, I didn't understand that command.")

    def run(self):
        self.speak("Pip is online and ready.")
        while self.is_running:
            text = self.listen(timeout=5, phrase_time_limit=5)
            if self.wake_word in text:
                direct_cmd = text.replace(self.wake_word, "").strip()
                if direct_cmd:
                    self.execute_command(direct_cmd)
                else:
                    self.speak("Yes, how can I help?")
                    cmd = self.listen(timeout=6, phrase_time_limit=8)
                    self.execute_command(cmd)


if __name__ == "__main__":
    assistant = PipAssistant(wake_word="pip", language="en-US")
    try:
        assistant.run()
    except KeyboardInterrupt:
        print("\nDastur to'xtatildi.")
        sys.exit(0)
