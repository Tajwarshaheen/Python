import pyttsx3 
engine = pyttsx3.init();
text = input("Enter your Text")
engine.save_to_file(text,'audio.mp4')
engine.runAndWait()
print("Audio Save")