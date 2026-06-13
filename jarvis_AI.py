# Imported Modules

import pyttsx3
import speech_recognition as sr
import webbrowser
from google import genai
from dotenv import load_dotenv
import os

# API integration

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Initialize Jarvis

initialize_jarvis = "Initializing Jarvis..."
print(initialize_jarvis)

#Chat created

chat = client.chats.create(
    model="gemini-2.5-flash"
)

#Speak function

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

#Reply function    

def process_command(c):
    if "google" in c.lower():
        webbrowser.open("https://google.com")
    elif "youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    else :
        response = chat.send_message(
        f"Answer briefly in 1-2 sentences: {c}"
        )

        answer = response.text

        print(answer)
        speak(answer)

#Starting of Jarvis

speak(initialize_jarvis)

# Initialize recognizer

recognizer = sr.Recognizer()
with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source, duration=1)

    # Capture live audio from microphone

while True:
# Jarvis inactivated by default
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio_data = recognizer.listen(source, timeout=2, phrase_time_limit=2)
            print("Recognizing...")

            # Use Google Web Speech API
            command = recognizer.recognize_google(audio_data)

            # input Command

            print(f"Transcription: {command}")

            if("jarvis" in command.lower()):
                print("Jarvis Activated ---")
                print("Yes?")
                speak("Yes?")

                # Jarvis Activated here

                while True:
                    with sr.Microphone() as source:
                        print("Listening...")
                        audio_data = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    print("Recognizing...")

                    # Use Google Web Speech API
                    command = recognizer.recognize_google(audio_data)

            # input Command

                    print(f"Transcription: {command}")

            # To diactivte Jarvis

                    if "stop" in command.lower() or "exit" in command.lower() or "goodbye" in command.lower():
                        speak("goodbye!!")
                        break;
                    
                    process_command(command)

            # Handle error
            
    except Exception as e:
        print(e)