
import pyttsx3
from datetime import datetime
# Initialize the SAPI5 speech engine
engine = pyttsx3.init('sapi5')

# Get all available voices
voices = engine.getProperty('voices')

# Display available voices
# for index, voice in enumerate(voices):
#     print(index, voice.id)

# Select voice
engine.setProperty('voice', voices[2].id)



# Function to convert text into speech
def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wiseme():

    #hour = int(datetime.datetime.now().hour)
    hour = int(datetime.now().hour)

    if hour >= 0 and hour < 12:
        speak("Good Morning sir!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon sir! ")
    else:
        speak("Good Evening sir! ")   

    speak("I am jarvis, i am here your voice Ai Assistance,  I can help you open applications, search the internet,play music, check the weather, tell you the current timeand date, and answer your questions.  please tell me about yourself,  how can i help you today ")   




# Main program
if __name__ == "__main__":
    #speak("Junaid is a good boy")
    #wiseme()

    
    # speak("Good Morning sir!")
    # speak("I am Jarvis, your personal AI assistant.")
    

    engine.say("Good Morning sir!")
    engine.say("I am Jarvis, your personal AI assistant.")
    engine.runAndWait()