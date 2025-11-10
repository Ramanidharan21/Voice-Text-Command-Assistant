import speech_recognition as sr
import pyttsx3
import threading

engine=pyttsx3.init()
lock=threading.Lock()
engine.setProperty('rate',170)
engine.setProperty('voice',engine.getProperty('voices')[1].id)

def speak(text):
    def run():
        with lock:
            engine.say(text)
            engine.runAndWait()
    threading.Thread(target=run).start()
def speech_to_text(audio_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio=recognizer.record(source)

    try:
        text=recognizer.recognize_google(audio,language='en-in')
        return text
    except sr.UnknownValueError:
        return "can't understand"
    except sr.RequestError:
        return "Speech service unavailable"
    
