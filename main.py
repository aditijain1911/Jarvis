# # import speech_recognition as sr
# # import webbrowser ## it is built in module  
# # import pyttsx3
# # pip install pocket sphinx

# # recognizer = sr.Recognizer()
# # engine = pyttsx3.init()

# # def speak(text):

# #     # List all text
# #       text = engine.getProperty('text')
# # for index, text in enumerate(text):
# #     print(f"Text {index}: {text.name} - {text.id}")

# # # Set voice (example: 0 for male, 1 for female — varies by system)
# #     engine.setProperty('text', text[1].id)  
# # # Change index to switch voice

# #     engine.say(text)
# #     engine.runAndWait()
# # if __name__ == "__main__":
# #     speak("how can i help you")

# import speech_recognition as sr
# import webbrowser
# import pyttsx3
# import musicLibrary
# import requests
# # pip install pocket sphinx
# recognizer = sr.Recognizer()
# engine = pyttsx3.init()
# newsapi = "590e2589e7f242c6a9fd041f4f223376"

# def speak(text):
    
#     engine.say(text)
#     engine.runAndWait()

# def processCommand(c):
    
#     if "open google" in c.lower():
#         webbrowser.open("https://www.google.co.in/")
#     elif "open facebook" in c.lower():
#         webbrowser.open("https://www.facebook.com/")  
#     elif "open instagram" in c.lower():
#         webbrowser.open("https://www.instagram.com/")
#     elif "open you tube" in c.lower():
#         webbrowser.open("https://www.youtube.com/")
#     elif "open linkedin" in c.lower():
#         webbrowser.open("https://in.linkedin.com/") 
#     elif c.lower().startswith("play"):
#         song = c.lower().split(" ")[1]
#         link = musicLibrary.music[song]  
#         webbrowser.open(link)   


#     elif "news" in c.lower():
#         r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey=590e2589e7f242c6a9fd041f4f223376")  
#         ## can use api key also from newsapi
#         if r.status_code == 200:
#              # parse the json response
#              data = r.json()
#              # extract the articles
#              articles = data.get('articles', [])

#              #print the headlines
#              for article in articles:
#                  speak(article['title'])
            
#     else:
#         # let openai handle the request
#         speak("failed to fetch")     

# if __name__ == "__main__":
#     speak("Initialising Jarvis...")
#     while True:
#         # listen for the wake word "jarvis"
#         # obtain audio from the microphone
#         r = sr.Recognizer()

#         print("recognizing...")
#         try:
#             with sr.Microphone() as source:
#                 print("listening....")
#                 recognizer.adjust_for_ambient_noise(source)
#                 audio = r.listen(source, timeout=1, phrase_time_limit =1)
#             word = r.recognize_google(audio)
#             if(word.lower() == "jarvis"):
#                 speak("yes")
#                 # listen for command
#                 with sr.Microphone() as source:
#                     print("jarvis active...")
#                     audio = r.listen(source)
#                     command = r.recognize_google(audio)

#                     processCommand(command)


#         except Exception as e:
#             print(f"error: {e}")  
#             speak("Sorry engineer aditi mam")  





import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import musicLibrary   # make sure this file exists

# ---------------- TEXT TO SPEECH ---------------- #

engine = pyttsx3.init()

# Optional: change voice (0 = male, 1 = female)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

engine.setProperty('rate', 170)


def speak(text):
    print("apoorv:", text)
    engine.say(text)
    engine.runAndWait()


# ---------------- SPEECH RECOGNIZER ---------------- #

recognizer = sr.Recognizer()

# Your News API key
newsapi = "590e2589e7f242c6a9fd041f4f223376"


# ---------------- COMMAND PROCESSOR ---------------- #

def processCommand(command):

    command = command.lower()

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    # play music
    elif command.startswith("play"):

        song = command.replace("play", "").strip()

        if song in musicLibrary.music:
            speak(f"Playing {song}")
            webbrowser.open(musicLibrary.music[song])
        else:
            speak("Song not found in music library")

    # news
    elif "news" in command:

        speak("Fetching latest news")

        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()

            articles = data.get("articles", [])

            for article in articles[:5]:
                speak(article["title"])

        else:
            speak("Failed to fetch news")

    else:
        speak("Command not recognized")


# ---------------- MAIN PROGRAM ---------------- #

if __name__ == "__main__":

    speak("Initializing apoorv")

    while True:

        try:

            print("\nWaiting for wake word 'apoorv'...")

            with sr.Microphone() as source:

                recognizer.adjust_for_ambient_noise(source, duration=1)

                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio)

            print("You said:", word)

            if word.lower() == "apoorv":

                speak("Yes, how can I help you")

                with sr.Microphone() as source:

                    recognizer.adjust_for_ambient_noise(source, duration=1)

                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)

                command = recognizer.recognize_google(audio)

                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            print("Listening timeout...")

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print("Error:", e)











































