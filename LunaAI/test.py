import sys

print("Python executable:", sys.executable)
print("Python version:", sys.version)

try:
    import speech_recognition as sr
    print("SpeechRecognition imported successfully!")
except Exception as e:
    print(e)