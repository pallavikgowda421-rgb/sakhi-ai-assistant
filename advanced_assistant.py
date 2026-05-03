import speech_recognition as sr
import pyttsx3
import pywhatkit
import webbrowser
import tkinter as tk

from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

engine = pyttsx3.init()

# ---------------- SPEAK ----------------
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- LISTEN ----------------
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return None

    try:
        return r.recognize_google(audio, language='en-IN').lower()
    except:
        return None

# ---------------- OPENAI ----------------
def chatgpt_reply(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Sakhi AI assistant. You help with daily tasks."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except:
        return "AI error"

# ---------------- WHATSAPP ----------------
def send_whatsapp():
    speak("Tell phone number")
    number = listen()

    if not number:
        return

    number = ''.join(filter(str.isdigit, number))

    if len(number) != 10:
        speak("Invalid number")
        return

    number = "+91" + number

    speak("Message?")
    msg = listen()

    if msg:
        pywhatkit.sendwhatmsg_instantly(number, msg)

# ---------------- 🚖 CAB BOOKING ----------------
def book_cab():
    speak("Where is your pickup location?")
    pickup = listen()

    if not pickup:
        speak("Pickup not detected")
        return

    speak("Where do you want to go?")
    destination = listen()

    if not destination:
        speak("Destination not detected")
        return

    speak("Which cab service do you want? Uber, Ola, or Rapido?")
    service = listen()

    if not service:
        service = "uber"

    pickup_encoded = pickup.replace(" ", "+")
    dest_encoded = destination.replace(" ", "+")

    service = service.lower()

    if "uber" in service:
        url = f"https://m.uber.com/ul/?action=setPickup&pickup=my_location&dropoff[formatted_address]={dest_encoded}"
        speak("Opening Uber")

    elif "ola" in service:
        url = f"https://book.olacabs.com/?pickup={pickup_encoded}&drop={dest_encoded}"
        speak("Opening Ola")

    elif "rapido" in service:
        url = "https://www.rapido.bike/"
        speak("Opening Rapido")

    else:
        url = "https://m.uber.com"
        speak("Opening Uber by default")

    webbrowser.open(url)
    speak(f"Booking from {pickup} to {destination} using {service}")

# ---------------- 🎬 MOVIE BOOKING ----------------
def book_movie():
    speak("Which movie?")
    movie = listen()

    speak("Which city?")
    city = listen()

    url = f"https://in.bookmyshow.com/explore/movies-{city}"
    webbrowser.open(url)

# ---------------- 🍔 FOOD ORDER ----------------
def order_food():
    speak("What food do you want?")
    food = listen()

    speak("Swiggy or Zomato?")
    app = listen()

    if app and "zomato" in app:
        url = f"https://www.zomato.com/search?q={food}"
    else:
        url = f"https://www.swiggy.com/search?query={food}"

    webbrowser.open(url)

# ---------------- ▶️ YOUTUBE (FIXED) ----------------
def youtube_handler():
    speak("I am opening YouTube")

    webbrowser.open("https://www.youtube.com")

    speak("Do you want to search something on YouTube? yes or no")
    ans = listen()

    if ans and "yes" in ans:
        speak("What should I search?")
        video = listen()

        if video:
            url = f"https://www.youtube.com/results?search_query={video.replace(' ', '+')}"
            webbrowser.open(url)

# ---------------- EXECUTE ----------------
def execute(command):

    if not command:
        return

    if "cab" in command:
        book_cab()

    elif "whatsapp" in command:
        send_whatsapp()

    elif "youtube" in command:
        youtube_handler()

    elif "movie" in command or "ticket" in command:
        book_movie()

    elif "food" in command or "order" in command:
        order_food()

    elif "search" in command:
        speak("What should I search?")
        q = listen()
        if q:
            webbrowser.open(f"https://google.com/search?q={q}")

    elif "hello" in command:
        speak("Hello! I am Sakhi AI")

    elif "emergency" in command:
        speak("Emergency mode activated")

    else:
        reply = chatgpt_reply(command)
        speak(reply)

# ---------------- GUI ----------------
def start_listening():
    command = listen()
    execute(command)

root = tk.Tk()
root.title("Sakhi AI Assistant")

btn = tk.Button(root, text="🎤 Speak", command=start_listening, height=2, width=20)
btn.pack(pady=20)

speak("Sakhi AI started")

root.mainloop()