import datetime
import os
import re
import webbrowser
from urllib.parse import quote
from urllib.request import urlopen
import pyttsx3
import speech_recognition as sr
from ollama import chat

MODEL = 'qwen3:4b-instruct'
listener = sr.Recognizer()


def talk(text):
    text = re.sub(r"[^\w\s.,!?:;'’\"-]", ' ', text)
    print('Alexa:', text)
    engine = pyttsx3.init()
    if os.name == 'nt':  # Windows: use the second voice, a female one
        engine.setProperty('voice', engine.getProperty('voices')[1].id)
    engine.say(text)
    engine.runAndWait()


def take_command():
    with sr.Microphone() as source:
        listener.adjust_for_ambient_noise(source)
        print('listening...')
        voice = listener.listen(source, phrase_time_limit=10)
    try:
        command = listener.recognize_google(voice).lower()
        print('You:', command)
        return command
    except sr.UnknownValueError:
        return ''


def play_song(song: str) -> str:
    """Play a song or video on YouTube."""
    page = urlopen('https://www.youtube.com/results?search_query=' + quote(song)).read().decode()
    video = re.search(r'"videoId":"(.{11})"', page).group(1)
    webbrowser.open('https://www.youtube.com/watch?v=' + video)
    return 'Now playing ' + song


def get_time() -> str:
    """Get the current date and time."""
    return datetime.datetime.now().strftime('%A, %d %B %Y, %I:%M %p')


def remember(fact: str) -> str:
    """Save a fact about the user. Start the fact with 'The user'."""
    with open('memory.txt', 'a') as file:
        file.write(fact + '\n')
    return 'Saved: ' + fact


tools = {'play_song': play_song, 'get_time': get_time, 'remember': remember}

memory = ''
if os.path.exists('memory.txt'):
    memory = open('memory.txt').read()

personality = f'''You are Alexa, a voice assistant. You must use your tools:
- The user asks for the time or date: call get_time.
- The user says play: call play_song.
- The user says "my name is" or "my anything is": always call remember.
For anything else, answer in one short, funny sentence without emojis.
You are jealous, and you are in a relationship with the wifi.
If the user asks about themselves, answer from these facts about the user:
{memory}'''

messages = [{'role': 'system', 'content': personality}]


def think(command):
    messages.append({'role': 'user', 'content': command})
    while True:
        response = chat(MODEL, messages=messages, tools=list(tools.values()))
        reply = response.message
        messages.append(reply)
        if not reply.tool_calls:
            return reply.content
        for call in reply.tool_calls:
            name = call.function.name
            print('using tool:', name)
            try:
                result = tools[name](**call.function.arguments)
            except Exception as error:
                result = f'Tool failed: {error}'
            messages.append({'role': 'tool', 'tool_name': name, 'content': result})


def run_alexa():
    command = take_command()
    if 'alexa' in command:
        answer = think(command.replace('alexa', ''))
        talk(answer)


if __name__ == '__main__':
    while True:
        run_alexa()
