import speech_recognition as sr
import webbrowser as wb
import pyttsx3
import musicLibrary
import requests as rq
from google import genai
from gtts import gTTS
import pygame as pg

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "your_news_api"

def speak_old(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")

    # Initialize Pygame mixer
    pg.mixer.init()

    # Load the mp3 file
    pg.mixer.music.load("temp.mp3")

    # Play the mp3 file
    pg.mixer.music.play()

    # Keep the program running until the music stops playing
    while pg.mixer.music.get_busy():
        pg.time.Clock().tick(10)
        


def aiProcess(command):
    try:
        client = genai.Client(
            api_key="your_gemini_api"
        )
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""
            You are Jarvis, a voice assistant.

            Keep responses concise
            - Maximum 2-3 Sentences.
            - No bullet points.
            - No long explaination unless requested

            User: {command}
            """
        )

        return response.text

    except Exception as e:
        return f"Error: {e}"

def processCommand(c):
    if "open google" in c.lower():
        wb.open("https://google.com")
    elif "open facebook" in c.lower():
        wb.open("https://facebook.com")
    elif "open whatsapp" in c.lower():
        wb.open("https://whatsapp.com")
    elif "open instagram" in c.lower():
        wb.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        wb.open("https://linkedin.com")
    elif "open snapchat" in c.lower():
        wb.open("https://snapchat.com")
    elif "open youtube" in c.lower():
        wb.open("https://youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        wb.open(link)

    elif "news" in c.lower():
        r = rq.get(
    f"https://newsdata.io/api/1/latest?apikey={newsapi}&country=in&language=en"
)
        if r.status_code == 200:
            data = r.json()

            articles = data.get('results', [])

            speak("Here are the latest headlines")

            for article in articles[:5]:
                headline = article.get('title', 'No title')
                speak(headline)

        else:
            speak("Sorry sir, I could not fetch the news.")
    
    else:
        # Let Gemini handle the request:
        output = aiProcess(c)
        speak(output[:200])
    


if __name__ == "__main__":
    speak_old("Initialising Jarvis....")
    while True: 
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=3)
            word = r.recognize_google(audio)
            if "jarvis" in word.lower():
                speak_old("Yeah")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)
        
        except Exception as e:
            print("Error; {0}".format(e))
