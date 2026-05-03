import speech_recognition as sr

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5)
            command = r.recognize_google(audio)
            return command.lower()
        except:
            return None


def execute(command):
    if "hello" in command:
        return "Hello! How can I help?"

    elif "youtube" in command:
        return "Opening YouTube"

    elif "google" in command:
        return "Opening Google"

    else:
        return "Command received: " + command