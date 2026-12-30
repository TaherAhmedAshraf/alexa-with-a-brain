# Alexa with a brain

A voice assistant in Python with a free AI brain that runs on your own computer.
She answers questions, plays songs, tells the time and remembers you after a restart.

This is the sequel to [romantic-alexa](https://github.com/ProgrammingHero1/romantic-alexa).

## What you need

- A computer with 8 GB of RAM or more, a microphone and a speaker
- About 3 GB of free disk space
- Python 3.10 or newer (on Windows, 3.13 or older)
- Internet for hearing you (Google's free speech service) and for playing songs

The AI brain itself runs offline and needs no API key.

## Setup

1. Install Ollama from https://ollama.com and open it.
2. Download the brain (2.5 GB):

   ```
   ollama pull qwen3:4b-instruct
   ```

   Keep the word `instruct`. Plain `qwen3:4b` says its thinking out loud.

3. Linux and Mac only: install the system packages first, or `pyaudio` fails to build.

   Linux (Ubuntu or Debian):

   ```
   sudo apt install portaudio19-dev python3-dev espeak-ng
   ```

   Mac:

   ```
   brew install portaudio
   ```

4. Install the Python packages:

   ```
   pip install -r requirements.txt
   ```

5. Start Alexa:

   ```
   python alexa.py
   ```

   On Linux, `python alexa.py 2>/dev/null` hides the harmless `ALSA` and `jack` messages.
   It also hides real errors, so leave it off when something breaks.

Wait for `listening...`, then talk. Say "Alexa" in every sentence, or she ignores you.
The first answer is slower because the brain is loading.

## Things to say

- "Alexa, are you single?"
- "Alexa, what time is it?"
- "Alexa, play See You Again"
- "Alexa, my name is Jhankar and my anniversary is on March 5"
- Stop the program, start it again: "Alexa, when is my anniversary?"

To make her forget you, delete `memory.txt`. To stop her, press Ctrl+C.

## How it works

1. `take_command` turns your voice into text.
2. `think` sends the text to the AI, along with a list of Python functions it may use.
3. If the AI asks for a function, such as `play_song`, our code runs it and sends back the result.
4. `talk` reads the answer aloud.

To teach her something new, write a function with a one-line description, add it to
`tools`, and add a line about it to `personality`.

## Problems

| Problem | Fix |
| --- | --- |
| `Failed to connect to Ollama` | Open the Ollama app, or run `ollama serve` |
| `model not found` | Run the `ollama pull` command from step 2 |
| PyAudio will not install on Windows | Use Python 3.13 or older |
| She never answers | Say "Alexa" in the sentence, and check the microphone settings |
| `list index out of range` in `talk` | Windows has only one voice installed: change `[1]` to `[0]` |
| `Python.h` or `portaudio.h` not found | Do step 3, then step 4 again |
| `RequestError` | Check your internet connection |
