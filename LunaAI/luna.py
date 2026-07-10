import pyttsx3
import speech_recognition as sr
import datetime
import wikipediaapi
import webbrowser
import os


wiki = wikipediaapi.Wikipedia(
    language='en',
    user_agent='LunaAI/1.0 (surojsnehitha5@gmail.com)'
)


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)


'''def speak(audio):
    engine.say(str(audio))
    engine.runAndWait()'''
    
def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    engine.stop()
    
        
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am Luna. Please tell me how may I help you")


# r.adjust_for_ambient_noise(source, duration=1)
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 2
        # r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please.....")
        return "None"
    return query


# Music Library
music = {
    "tamasha": r"D:\Playlists\Tamasha.mp3",
    "kalank": r"D:\Playlists\Tabaah Ho Gaye.mp3",
    "ravan": r"D:\Playlists\Dildara.mp4",
    "thama": r"D:\Playlists\Dilbar Ki Aankhon.mp3",
}


if __name__ == "__main__":
    wishMe()

    while True:
        query = takeCommand().lower()
        if 'hi' in query:
            speak("Hi Snehitha, I am a personal AI desktop assistant Luna.")
            
        elif 'thank you' in query:
            speak("You're welcome snehitha")
            
            
        elif 'open chat GPT' in query:
            speak("Opening chat GPT")
            webbrowser.open("chatgpt.com")

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("youtube.com")
            
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")
            
        elif 'open stack overflow' in query:
            speak("Opening Stack Overflow")
            webbrowser.open("stackoverflow.com")
            
        elif 'open github' in query:
            speak("Opening GitHub")
            webbrowser.open("github.com")
        
        elif "play music" in query:
            speak("Which song would you like to play?")
            song_name = takeCommand().lower()

            if song_name in music:
                speak(f"Playing {song_name}")
                os.startfile(music[song_name])
            else:
                speak("Sorry, I couldn't find that song.")
                       
        elif "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            print(current_time)
            speak(f"The current time is {current_time}")
            
        elif 'open code' in query:
            codePath = "C:\\Users\\Admin\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)
            
        elif 'open notepad' in query:
            notepadPath = "C:\\Windows\\System32\\notepad.exe"
            os.startfile(notepadPath)
            
        elif 'open calculator' in query:
            calculatorPath = "C:\\Windows\\System32\\calc.exe"
            os.startfile(calculatorPath)
            
        elif 'open command prompt' in query:
            cmdPath = "C:\\Windows\\System32\\cmd.exe"
            os.startfile(cmdPath)
            
        elif 'open camera' in query:
            speak("Opening Camera")
            os.system("start microsoft.windows.camera:")
            
        elif 'open files' in query:
            speak("Opening files")
            os.system("C:\Windows\explorer.exe")
            
        elif 'open mail' in query:
            speak("Opening Gmail")
            webbrowser.open("gmail.com")
                
        elif 'wikipedia' in query:
            speak("What should I search on Wikipedia?")
            topic = takeCommand().lower()
            if topic == "none":
                speak("I didn't hear anything.")
                continue
            print("Searching for:", topic)
            page = wiki.page(topic)
            if page.exists():
                results = page.summary[:500]
                print(results)
                speak("According to Wikipedia")
                speak(results)
            else:
                speak("Sorry, I couldn't find that topic.")
        elif 'bye' in query or 'goodbye luna' in query:
            speak("Goodbye! Have a nice day.")
            break


