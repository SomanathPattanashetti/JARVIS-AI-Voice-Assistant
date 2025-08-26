import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import time
import os


recognizer = sr.Recognizer()
ttsx = pyttsx3.init()
engine = pyttsx3.init()
newsapi = "aJyqRORTaHGM0Po4mOAfkdeoCGBGF" # API key ADD your own


def speak_old(text):
    engine.say(text)
    engine.runAndWait()


def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

    # Initialize the mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load("temp.mp3")

    # Play the song
    pygame.mixer.music.play()

    # Set the speech speed (higher value = faster, default is 1.0)
    tts = gTTS(text, lang='en', slow=False)
    while pygame.mixer.music.get_busy():
        time.sleep(1)

    pygame.mixer.music.unload()  # Stop the music after playing
    os.remove("temp.mp3")  # Clean up the temporary file


def ai_process(command):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key="sk-or-v1-", # API key ADD your own
    )

    completion = client.chat.completions.create(
        model="deepseek/deepseek-r1-0528:free",
        messages=[
            {
                "role": "system", "content": "you are a virtual assistant named Jarvis skilled in general tasks like alexa and google cloud.Give short and precise answers to the user queries. Do not give any extra information unless asked for it."
             },
            {"role": "user", "content": command}
        ]
    )

    print("AI Response: " + completion.choices[0].message.content)
    return completion.choices[0].message.content


def process_command(command):
    print("Command received: " + command)

    if ("open google" in command.lower()):
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif ("open youtube" in command.lower()):
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif ("open linkedin" in command.lower()):
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif command.lower().startswith("play"):
        song = command.lower().split(" ")[1]
        link = musicLibrary.my_music[song]
        webbrowser.open(link)

    elif "news" in command.lower():
        speak("Fetching the latest news")
        r = requests.get(
            f"https://api.thenewsapi.com/v1/news/top?country=in&language=en&api_token={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get("data", [])  # Fixed get usage
            print(f"Fetched {len(articles)} articles.")
            if not articles:
                print("No articles found in response:", data)
                speak("Sorry, I could not find any news articles.")
            for article in articles:
                speak(article.get("title", "No title available"))
        else:
            print(f"News API error {r.status_code}: {r.text}")
            speak("Sorry, I could not fetch the news due to an API error.")
    else:
        # let open ai to handle the command
        output = ai_process(command)
        speak(output)


if __name__ == "__main__":

    speak("initializing jarvis...")

    while True:
        # listen for the wake word "jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                # Increased time limits
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            try:
                word = r.recognize_google(audio)
                print(f"Recognized: {word}")  # Print what was recognized
                if "jarvis" in word.lower():  # More flexible wake word check
                    speak("Yaa i am listening...")
                    # listen for the command
                    with sr.Microphone() as source:
                        print("Jarvis activated...")
                        audio = r.listen(source, timeout=5,
                                         phrase_time_limit=5)
                        try:
                            command = r.recognize_google(audio)
                            print(f"Command: {command}")
                            process_command(command)
                        except Exception as e:
                            print(f"Could not understand command: {e}")
                else:
                    print("Wake word not detected.")
            except Exception as e:
                print(f"Could not understand audio: {e}")

        except Exception as e:
            print(f"Error; {e}")
