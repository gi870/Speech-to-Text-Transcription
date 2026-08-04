import speech_recognition as sr
import time
recognizer = sr.Recognizer()
audio_file = "voice.wav"

with sr.AudioFile(audio_file) as source: 
    print("Listening.....")

    audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)
        print("\nTranscribed Text:")
        print(text)
    except sr.UnknownValueError:
        print("not understandable")
    except sr.RequestError:
         print("Unservicable")