import speech_recognition as sr
r = sr.Recognizer()
with sr.Microphone() as sourse:
    print("I am listening...")
    audio = r.listen(sourse)

try:
    text = r.recognize_google(audio)
    print("you said:", text)
except Exception as e:
    print("the problem is:", e)
    print("sorry! i could not hear clearly, repeat it again please.")