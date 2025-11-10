import os
# import webbrowser
import time
from speech import speak
import subprocess

def execute_command(command):
    response=""

    if "open vs code" in command:
        response="Opening Visual Studio Code"
        #os.system("code")
        subprocess.Popen([r"C:\Users\RAMANIRD_21\AppData\Local\Programs\Microsoft VS Code\Code.exe"])
    elif "open youtube" in command:
        response="Opening youtube"
        #webbrowser.open_new_tab("https://www.yotutube.com")
        os.startfile("https://www.youtube.com") 
    elif "open google" in command:
        response="Opening google"
        #webbrowser.open_new_tab("https://www.google.com")
        os.startfile("https://www.google.com")
    elif "open notepad" in command:
        response="Opening Notepad"
        #os.system("C:\\Windows\\System32\\notepad.exe")
        subprocess.Popen(["notepad.exe"])  
    elif "what time now" in command:
        curr_time=time.strftime("%I:%M:%p")
        response=f"The time is {curr_time}"
    else:
        response="Can't understand the command"
    
    speak(response)
    return response