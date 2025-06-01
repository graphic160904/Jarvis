import speech_recognition as sr
import webbrowser
import pyttsx3

recogniser = sr.Recognizer()
engine = pyttsx3.init(driverName='nsss')  # ✅ Use macOS driver

def speak(text):
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak("Hey sir, how may I help you?")
