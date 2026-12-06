import pyttsx3

engine = pyttsx3.init()

engine.save_to_file(
    "Hello Rahul, this is an AI generated voice for VoiceGuard testing.",
    "fake_voice.wav"
)

engine.runAndWait()

print("Fake voice created!")