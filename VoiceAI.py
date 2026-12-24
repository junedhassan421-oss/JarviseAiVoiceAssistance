import subprocess
#import dt from datetime
from datetime import datetime

import speech_recognition as sr

import wikipedia
wikipedia.set_user_agent(
    "JarvisVoiceAssistant/1.0 (personal educational project)"
)

import webbrowser
import os
import random
#music_dir = r"C:\Music"


import smtplib

contacts = {
    "juned": "juned@example.com",
    "raza": "raza@example.com",
    "friend": "friend@example.com"
}

contacts1 = {
    "junaid": "9876543210",
    "raza": "9876543211",
    "friend": "9876543212"
}

music_dir = r"C:\Users\junai\Music\iTunes\music"


# def speak(audio):
#     ps_script = f'''
#     Add-Type -AssemblyName System.Speech
#     $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
#     $s.Speak("{audio}")
#     $s.Dispose()
#     '''

#     subprocess.run(
#         ["powershell", "-NoProfile", "-Command", ps_script],
#         check=True
#     )


def sendEmail(to , content):
    
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('junedhassan421@gmail.com', 'uxcg zcgy ukxb etgy')
    server.sendmail('junedhassan421@gmail.com', to , content)

    server.quit()



# speak fun taxt lekr voice generate kr raha h or speek kr raha 
def speak(text):
    ps_script = '''
    Add-Type -AssemblyName System.Speech
    $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $text = [Console]::In.ReadToEnd()
    $s.Speak($text)
    $s.Dispose()
    '''

    subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps_script],
        input=text,
        text=True,
        encoding="utf-8",
        check=True
    )

# its take microphones input from the user and return String output  , jo apne bola h usko string me return krega
def takeCommand():

    # dock string '''    '''

    r = sr.Recognizer()

    # with sr.Microphone() as source:
    #     print("Listening...")
    #     r.pause_threshold = 1
    #     audio = r.listen(source)

    with sr.Microphone() as source:
        print("Adjusting for background noise...")
        r.adjust_for_ambient_noise(source, duration=1)

        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        #query = r.recognize_azure
        #query = r.recognize_amazon
        #query = r.recognize_Cloude
        query = r.recognize_google(audio, language="en-in")  #  jo hum voice bolenge google recognise kr ke taxt bnayega or wo taxt safe hoga query var me 
        print(f"User said: {query}\n")   # yha wo taxt show hoga terminal me jo user ne kaha bolah ho user said : uservoice 

    except Exception as e:
        print(e)
        print("Say that again please...")
        return "None"

    return query


def wiseme():
    hour = datetime.now().hour


    if hour >=0 and hour < 12:
        speak("Good morning sir!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon sir!")



    else:
        speak("Good Evening sir!")

    speak("I am Jarvis, Version 1.0, powered by advanced AI technology with terabytes of digital data — Your Personal AI Assistant.Designed and developed to serve you with intelligence, speed, and precision.I can open applications, browse the internet, search information, play music, check weather, manage reminders, and perform computer tasks.Your command is my priority.System ready, sir. How can I help you today??")            

# speak("Good morning sir!")
# speak("I am Jarvis, your personal AI assistant.")
# speak("All systems are online.")



def sendSMS(phone_number, message):
    # Yahan actual SMS sending mechanism connect hoga
    pass


if __name__ == "__main__":
    wiseme()
    ## Convert Lower cash string : lower()
    #query = takeCommand().lower()
    # while True:
    #     query = takeCommand().lower()

    ## logic for executing task based on query 
    # while True:
    #     query = takeCommand().lower()

    #     if 'wikipedia' in query:
    #         speak('searching wikipedia.....')
    #         query = query.replace("wikipedia", "")
    #         results = wikipedia.summary(query, sentences=2)
    #         speak("According to wikipedia ")
    #         speak(results)
     

    while True:
        query = takeCommand().lower()
        #print(query)

        if query == "none":
            continue

        if "wikipedia" in query:

            search_query = query.replace("wikipedia", "")
            search_query = search_query.replace("according to", "")
            search_query = search_query.replace("according", "")
            search_query = search_query.replace("recording", "")
            search_query = search_query.replace("hello jarvis", "")
            search_query = search_query.strip()

            if not search_query:
                speak("Please tell me what to search.")
                continue

            print("Wikipedia Search:", search_query)

            try:
                speak("Searching Wikipedia...")

                results = wikipedia.summary(
                    search_query,
                    sentences=2,
                    auto_suggest=True
                )

                print("Wikipedia Result:", results)

                speak("According to Wikipedia")
                speak(results)

            except wikipedia.exceptions.DisambiguationError:
                speak("There are multiple results. Please be more specific.")

            except wikipedia.exceptions.PageError:
                speak("Sorry, no Wikipedia page was found.")

            except Exception as e:
                print("Wikipedia Error:", e)
                speak("Sorry sir, I could not connect to Wikipedia.") 

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        #     speak("kya search krna hai .")
            
        #     item = takeCommand().lower().strip()
        #     if item != "none":
        #         webbrowser.open("https://" + item)
                          

        elif 'search google for' in query:
            search_query = query.replace("search google for", "").strip()

            if search_query:
                speak(f"Searching Google for {search_query}")
                webbrowser.open(
                    "https://www.google.com/search?q=" + 
                    search_query.replace(" ", "+")
                )
            else:
                speak("What should I search on Google?")

        elif 'open website' in query:
            speak("Tell me the website address.")

            website = takeCommand().lower().strip()

            if website != "none":
                webbrowser.open("https://" + website)


        elif 'open stackoverflow' in query:
            webbrowser.open("open stackoverflow.com")
        elif 'play music' in query:
            #music_dir = 'D:\\C:\music'
        
            songs = os.listdir(music_dir)
            print(songs)

            #os.startfile(os.path.join(music_dir, songs[0]))
            music_files = [
                song for song in songs
                if song.lower().endswith(('.mp3', '.wav', '.m4a'))
            ]
            if music_files:
                os.startfile(os.path.join(music_dir, music_files[0]))
                print("Now Playing:", music_files[0])
            else            :
                speak("No music found.")
            

        elif  'what the time ' in query:

            strtime =   datetime.now().strftime("%H:%M:%S")

            speak(f" sir the time is {strtime}")
 
        elif 'open code' in query:
            codepath = "C:\\Cooding\\Project\\PythonProjects\\JarviseAiVoiceAssistance"

            os.startfile(codepath)


        elif 'email to junaid' in query:
            try:

                speak("what to should i say?")
                content = takeCommand()
                to = "junedhassan421@gmail.com"
                sendEmail(to,content)
                speak("Email has been sent")

            except Exception as e:
                print(e)
                speak("Sorry my friends junaid bhai, i am not able to send this email")



        elif 'send email to' in query:
            name = query.replace('send email to', '').strip()

            if name in contacts:
                receiver_email = contacts[name]
                print("Receiver:", receiver_email)
                speak(f"Email address found for {name}")
            else:
                speak("Sorry, contact not found.")






            #        if song.lower().endswith(('.mp3', '.wav', '.m4a'))
            #    ]

            #    if music_files:
            #        song = random.choice(music_files)
            #        speak("Playing music")
            #        os.startfile(os.path.join(music_dir, song))
            #        print("Now Playing:", song)
            #    else:
            #        speak("No music files found in your music folder.")
        elif 'send message to' in query:
            name = query.replace('send message to', '').strip()

            if name in contacts1:
                phone_number = contacts1[name]

                speak("What message should I send?")
                message = takeCommand()

                 
                print("Receiver:", name)
                print("Phone:", phone_number)
                print("Message:", message)

                sendSMS(phone_number, message)  # Function CALL
                 
            else:
                speak("Sorry, contact not found.")
            



    # while True:
    #     query = takeCommand().lower()

    #     if query == "none":
    #         continue

    #     if "wikipedia" in query:

    #         speak("Searching Wikipedia...")

    #         search_query = query.replace("wikipedia", "")
    #         search_query = search_query.replace("according to", "")
    #         search_query = search_query.replace("according", "")
    #         search_query = search_query.replace("hello jarvis", "")
    #         search_query = search_query.strip()

    #         if not search_query:
    #             speak("Please tell me what to search.")
    #             continue

    #         try:
    #             results = wikipedia.summary(search_query, sentences=2)

    #             speak("According to Wikipedia")
    #             print(results)
    #             speak(results)

    #         except wikipedia.exceptions.DisambiguationError:
    #             speak("There are multiple results. Please be more specific.")

    #         except wikipedia.exceptions.PageError:
    #             speak("Sorry, no Wikipedia page was found.")

    #         except Exception as e:
    #             print("Wikipedia Error:", e)
    #             speak("Sorry sir, I could not connect to Wikipedia.")





# import subprocess
# from datetime import datetime

# def speak(audio):
#     ps_script = f'''
#     Add-Type -AssemblyName System.Speech
#     $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
#     $s.Speak("{audio}")
#     $s.Dispose()
#     '''

#     subprocess.run(
#         ["powershell", "-NoProfile", "-Command", ps_script],
#         check=True
#     )


# def wiseme():
#     hour = datetime.now().hour

#     if hour < 12:
#         speak("Good morning sir!")
#     elif hour < 18:
#         speak("Good afternoon sir!")
#     else:
#         speak("Good evening sir!")

#     speak(
#         "I am Jarvis, Version 1.0, powered by advanced AI technology. "
#         "Your personal AI assistant. Designed to serve you with intelligence, "
#         "speed, and precision. I can open applications, browse the internet, "
#         "search information, play music, check weather, manage reminders, "
#         "and perform computer tasks. System ready, sir. "
#         "How can I help you today?"
#     )


# if __name__ == "__main__":
#     wiseme()


