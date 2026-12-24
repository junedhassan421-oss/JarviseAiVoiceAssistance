# import pyttsx3  # ye library text ko speech me convert karne ke liye use hoti hai
# engine = pyttsx3.init('sapi5')  # ye engine ka object create kar raha hai iska matlab hai ki ye text ko speech me convert karega , or sapi5 ka mtlb h ki 
# voices = engine.getProperty('voices')  # iska used voice ke sara properties ko access ke liye

# # voice select kon sa charecter ka voice chahiye
# # print(voices[1].id)
# # print(voices[0].id)
# # print(voices[2].id)
# #print(voices)    all voice print 

# engine.setProperty('voice',voices[0].id)  # voice select kon sa charecter ka voice chahiye



# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()

# if __name__ "" "__main__"   : 
#     speak("Junaid is a good boy")



# import pyttsx3

# # Initialize the SAPI5 speech engine
# engine = pyttsx3.init('sapi5')

# # Get all available voices
# voices = engine.getProperty('voices')

# # Display available voices
# # for index, voice in enumerate(voices):
# #     print(index, voice.id)

# # Select voice
# engine.setProperty('voice', voices[0].id)

# # Function to convert text into speech
# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()


# def wiseme():
#     hour = int(datetime.now().hour)  # hour milega int me type cast hokr 0 se 24 tk 
#     if hour >= 0 and hour < 12:
#         speak("Good morning!")
#     elif hour >= 12 and hour < 18:
#         speak("Good Afternoon")

#     else:
#         speak("Good Evening")

#     #speak("")    

# # Main program
# if __name__ == "__main__":
#     #speak("Junaid is a good boy")
#     wiseme()
#     introduction = """
#     I am Jarvis, your personal AI voice assistant.
#     I am here to make your daily tasks easier and smarter.
#     I can help you open applications, search the internet,
#     play music, check the weather, tell you the current time
#     and date, and answer your questions.
#     You can simply give me a voice command,
#     and I will do my best to assist you.
#     So, sir, how may I help you today?
#     """

#     #speak(introduction)








import pyttsx3
from datetime import datetime

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)

# def speak(audio):
#     engine.stop()
#     engine.say(audio)

# def speak(audio):
#     engine.stop()
#     engine.say(audio)
#     engine.runAndWait()

def speak(audio):
    print("Speaking:", audio)
    engine.say(audio)
    engine.runAndWait()    

# def wiseme(introduction):
# def wiseme():
#     hour = int(datetime.now().hour)


#     # print("Greeting completed")
#     # print(introduction)
#     # speak(introduction)
    
#     if hour >= 0 and hour < 12:
#         speak("Good morning!")

#     elif hour >= 12 and hour < 18:
#         speak("Good afternoon!")

#     else:
#         speak("Good evening!")

#     #speak(introduction)
#     speak("I am Jarvis, Version 1.0, powered by advanced AI technology with terabytes of digital data — Your Personal AI Assistant.Designed and developed to serve you with intelligence, speed, and precision.I can open applications, browser the internet, search information, play music, check weather, manage reminders, and perform computer tasks.Your command is my priority.System ready, sir. How can I you today?")



# def wiseme():
#     hour = int(datetime.now().hour)

#     if hour >= 0 and hour < 12:
#         speak("Good morning, sir!")

#     elif hour >= 12 and hour < 18:
#         speak("Good afternoon, sir!")

#     else:
#         speak("Good evening, sir!")

#     # speak("""
#     # I am Jarvis, Version 1.0, your personal AI assistant,
#     # powered by advanced artificial intelligence and terabytes of digital data.

#     # I am designed to serve you with intelligence, speed, and precision.

#     # I can open applications, browse the internet, search for information,
#     # play music, check the weather, manage reminders,
#     # and help you with everyday computer tasks.

#     # All systems are online and ready.

#     # So, sir, how can I assist you today?
#     # """)
     
#     speak("Hello sir, I am Jarvis.") 

#     print("Greeting completed")

#     speak("Hello sir, I am Jarvis.")

#     print("Introduction completed")  


def wiseme():
    hour = int(datetime.now().hour)

    if hour < 12:
        speak("Good morning, sir!")
    elif hour < 18:
        speak("Good afternoon, sir!")
    else:
        speak("Good evening, sir!")

    print("Greeting completed")

    speak("I am Jarvis, Version 1.0.")
    print("Introduction completed")



# Main program
if __name__ == "__main__":

    # introduction = """
    # I am Jarvis, your personal AI voice assistant.
    # I am here to make your daily tasks easier and smarter.
    # I can help you open applications, search the internet,
    # play music, check the weather, tell you the current time
    # and date, and answer your questions.
    # You can simply give me a voice command,
    # and I will do my best to assist you.
    # So, sir, how may I help you today?
    # """

    # wiseme(introduction)

    wiseme()
