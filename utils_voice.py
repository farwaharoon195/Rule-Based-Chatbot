import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

# TEXT TO SPEECH
def speak(text):
    engine.say(text)
    engine.runAndWait()

# SPEECH TO TEXT
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        return "Sorry, I didn't catch that"