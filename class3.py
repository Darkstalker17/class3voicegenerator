import pyttsx3

def speak(text):
    engine = pyttsx3.init("nsss")

    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    for voice in voices:
        if voice.name == "Samantha":
            engine.setProperty("voice", voice.id)
            break

    engine.say(text)
    engine.runAndWait()
    engine.stop()

def main():
    print("AI VOICE LAB")
    print("============")

    print("Voice ready!")
    print("Type anything and press Enter.")
    print("Type 'exit' to quit.")

    speak("Hello! Type anything and I will speak it.")

    while True:
        text = input("\n You: ").strip()

        if text.lower() == "exit":
            print("Exiting...")
            speak("Goodbye!")
            break
        
        elif text == "":
            print("Please enter some text.")
        
        else:
            print("Speaking...")
            speak(text)

if __name__ == "__main__":
    main()