#Final project for CS50P.
#A CHATBOT that can answer questions about weather,definations and can tell jokes.
import os
from dotenv import load_dotenv
import requests
import cowsay
import pyttsx3
import sys
def main():
    pyttsx3.init().stop()
    print("Hello! What should I call you?")
    n=input("User: ")
    p=f"Nice to meet you, {n}! How can I assist you today? You can ask me about the weather, definitions, or even ask for a joke! Type 'bye' or 'goodbye' to end the chat."
    display_speak(p)   
    while True:
        req=input(f"{n}: ").lower().strip()
        if req == "bye" or req == "goodbye":
            response="Ciao! It was nice chatting with you. Have a great day!"
            display_speak(response)
            sys.exit()
        o = get_bot_response(req)
        display_speak(o)
        save =input("Do you want to save this conversation? (yes/no): ").lower().strip()
        if save == "yes":
            history(n, req, o )
def initialize_engine():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    return engine
def display_speak(q):
    if "Sorry" in q or "Error" in q:
        cowsay.ghostbusters(q)
    elif "Nice to meet you" in q: 
        cowsay.cow(q)
    elif "The definition" in q or "weather" in q or "joke" in q:
        cowsay.tux(q)
    else:
        cowsay.cow(q)
    voice_engine=pyttsx3.init()
    voice_engine.setProperty('rate', 150)
    voice_engine.say(q)
    voice_engine.runAndWait()
    voice_engine.stop()
def get_bot_response(text):
    words = text.split()
    if "define" in words:
        try:
            i=words.index("define")
            t=words[i+1]
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{t}"
            g=requests.get(url)
            if g.status_code == 200:
                data = g.json()
                mean = data[0]['meanings'][0]['definitions'][0]['definition']
                return f"The definition of {t} is: {mean}"
            else:
                return f"Sorry, I couldn't find the definition for {t}."
        except (IndexError, KeyError):
            return "What is the word for me to define? Say define [word]."
    elif "weather" in words or "temperature" in words:
        try:
            if "in" in words:
                city = words[words.index("in") + 1]
            elif "at" in words:
                city = words[words.index("at") + 1]
            elif "of" in words:
                city = words[words.index("of") + 1]
            else:
                city = words[-1]
            load_dotenv()
            api_key =os.getenv("API_KEY")
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            g = requests.get(url)
            if g.status_code == 200:
                data = g.json()
                temp = data['main']['temp']
                desb = data['weather'][0]['description']
                return f"The weather in {city.title()} is {temp}°C with {desb}."
            else:
                return f"Sorry,I couldn't find weather data for {city}.Please check the city name is correct."
        except requests.exceptions.ConnectionError:
            return "Error! Please check your internet connection and try again."
        except Exception:
            return "Something went wrong with weather request."
    elif "joke" in words:
        try:
            url="https://official-joke-api.appspot.com/random_joke"
            g=requests.get(url)
            data=g.json()
            return f"Here is a joke :{data['setup']} ... {data['punchline']}"
        except requests.exceptions.RequestException:
            return "Sorry, I think the server is not in a good mood to tell jokes right now. Please try again later."
    else:
        return "Please check.I don't understand your request."
def history(n,query,res):
    with open("chathistory.csv", "a") as file:
        file.write(f"{n}:{query}|Bot:{res}\n")
        return "Conversation saved to chathistory.csv"
if __name__ == "__main__":
    main()
