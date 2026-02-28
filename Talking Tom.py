import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

def speak(text):
    voice = engine.getProperty("voice")
    #print(voice)
    engine.setProperty('voice',voice[3])
    engine.say(text)
    engine.runAndWait()

#speak("Namaskara")

def revoice():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Say Something.....")
            r.pause_threshold = 1
            audio = r.listen(source)
    except Exception as e:
        print("MicroPhone is NotFound...")
        print(e)
    try:
        print("Listening.....")
        query = r.recognize_google(audio,language='en-in')
        print(f"you Said :- {query}")
        return query
    except Exception as e:
        print("Say Again...")

#text = "hi"
#while text!= "exit":
text = revoice()
speak(text)






