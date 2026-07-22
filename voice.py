import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1)

voices = engine.getProperty("voices")

# Female voice if available
if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)


def speak(name, seat):

    text = f"""
    Welcome {name}.
    Your seat number is {seat}.
    Have a safe journey.
    """

    engine.say(text)
    engine.runAndWait()


# Test
if __name__ == "__main__":
    speak("Rahul Sharma", 2)