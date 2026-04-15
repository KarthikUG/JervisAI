import os
import time
import subprocess
import webbrowser
import wikipedia
import datetime
import requests

import speech_recognition as sr
import pyttsx3

# Initialize engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def wishMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language='en-in')
        print("You said:", command)
    except Exception:
        speak("Sorry, please say that again")
        return "none"

    return command.lower()

def getWeather(city):
    api_key = "49a064b729b5ee8896724a84862721ef"  # put your OpenWeather API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != "404":
        temp = data["main"]["temp"] - 273  # Kelvin → Celsius
        humidity = data["main"]["humidity"]
        desc = data["weather"][0]["description"]

        speak(f"Temperature is {temp:.2f} degree Celsius")
        speak(f"Humidity is {humidity} percent")
        speak(f"Weather is {desc}")
    else:
        speak("City not found")

# MAIN
if __name__ == "__main__":
    speak("Loading your AI assistant JARVIS")
    wishMe()

    while True:
        speak("How can I help you?")
        statement = takeCommand()

        if statement == "none":
            continue

        elif "bye" in statement or "stop" in statement:
            speak("Shutting down. Goodbye!")
            break

        elif "wikipedia" in statement:
            speak("Searching Wikipedia...")
            query = statement.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak(result)

        elif "open youtube" in statement:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in statement:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "open gmail" in statement:
            webbrowser.open("https://mail.google.com")
            speak("Opening Gmail")

        elif "time" in statement:
            time_now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time_now}")

        elif "weather" in statement:
            speak("Tell me city name")
            city = takeCommand()
            getWeather(city)

        elif "who are you" in statement:
            speak("I am JARVIS, your personal AI assistant")

        elif "who made you" in statement:
            speak("I was built by AiRobosoft")

        elif "search" in statement:
            query = statement.replace("search", "")
            webbrowser.open(f"https://www.google.com/search?q={query}")

        elif "shutdown" in statement:
            speak("Shutting down the system")
            subprocess.call("shutdown /s /t 5")