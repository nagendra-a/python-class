import pyttsx3
import pyaudio 
import webbrowser
import datetime

# initialize text to speech
engine = pyttsx3.init()

def speak(text):
    print("Assistent:",text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    
    try:
        print("REcognizing...")
        command = r.recognize_google(audio).lower()
        print("You said:",command)
    except Exception as e:
        speak("sorry,I didn't catch that.please say it again.")
        return""
    
    return command
#functions
def open_youtube():
    webbrowser.open("https://www.youtube.com")
    speak("Opening Youtube")

def open_google():
    webbrowser.open("https://www.google.com")
    speak("Opening Google")

def tell_time():
    time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The current time is {time}")

def tell_joke():
    joke = "why do programmers prefer dark mode? Because light attracts bugs!"
    speak(joke)

def run_assitant():
    speak("Hello, I am your voice assistece. How can I help you?")

    while True:
        command = take_command()

        if "open youtube" in command:
            open_youtube()
        elif "open google" in command:
            open_google()
        elif "time" in command:
            tell_time()
        elif "joke" in command:
            tell_joke()
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        elif command == "":
            continue
        else:
            speak("Sorry , I don't  understand that command.")

#run
run_assitant()
        