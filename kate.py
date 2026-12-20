import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import wikipedia
import pyjokes
import time
import threading
import google.generativeai as genai

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

genai.configure(api_key=api_key)
# Initialize voice engine
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice

events = {}  # Dictionary to store scheduled events
stop_talking = False  # Flag to control speech stopping

# Function to speak text with interrupt feature
def talk(text):
    global stop_talking
    stop_talking = False  # Reset stop flag

    print("Kate:", text)
    engine.say(text)
    engine.runAndWait()  # Speak only if not interrupted

# Function to listen to user input
def take_command():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source)  # Reduce background noise
            voice = listener.listen(source)
            command = listener.recognize_google(voice).lower()
            print("You:", command)
            return command
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""

# Function to ask Gemini AI
def ask_gemini(prompt):
    try:
        model = genai.GenerativeModel("gemini-1.5-pro")
        response = model.generate_content(prompt)
        return response.text if response.text else "I couldn't generate a response."
    except Exception as e:
        return f"Error: {str(e)}"

# Function to check scheduled events
def check_events():
    while True:
        now = datetime.datetime.now().strftime('%H:%M')
        if now in events:
            talk(f"Reminder: {events[now]}")
            del events[now]  # Remove event after notifying
        time.sleep(60)

# Function to handle assistant commands
def run_kate():
    global stop_talking
    command = take_command()

    if not command:
        return  # Skip if no command is detected

    # Greeting Feature
    if 'hi kate' in command or 'hello kate' in command:
        talk("Hello! How can I assist you?")

    # Stop Talking Feature
    elif 'stop' in command:
        stop_talking = True
        engine.stop()  # Force stop speech
        print("Kate: Stopped talking.")

    elif 'bye bye' in command:
        talk("Goodbye! Have a great day.")
        exit()  # Exit the program

    elif 'time' in command:
        time_now = datetime.datetime.now().strftime('%I:%M %p')
        talk(f'Current time is {time_now}')

    elif 'who is' in command or 'what is' in command:
        person = command.replace('who is', '').replace('what is', '').strip()
        try:
            info = wikipedia.summary(person, sentences=2)  # Get 2 sentences for clarity
            talk(info)
        except:
            talk("I couldn't find that information.")

    elif 'joke' in command:
        talk(pyjokes.get_joke())

    elif 'set event' in command:
        talk("What time should I remind you? Say in HH:MM format.")
        event_time = take_command()
        talk("What is the event?")
        event_name = take_command()
        events[event_time] = event_name
        talk(f"Event set at {event_time} for {event_name}")

    elif 'show events' in command or 'my schedule' in command:
        if events:
            talk("Here are your scheduled events:")
            for time, event in events.items():
                talk(f"At {time}, {event}")
        else:
            talk("You have no scheduled events today.")

    elif 'delete event' in command:
        talk("What event time do you want to delete? Say in HH:MM format.")
        event_time = take_command()
        if event_time in events:
            del events[event_time]
            talk(f"Deleted event scheduled at {event_time}")
        else:
            talk("No event found at that time.")

    else:
        # Send unknown commands to Gemini AI
        response = ask_gemini(command)
        talk(response)

# Start event reminder thread
threading.Thread(target=check_events, daemon=True).start()

# Continuous listening for commands
while True:
    run_kate()
