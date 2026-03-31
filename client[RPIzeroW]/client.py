# Installation: pip install pocksphinix
# /---| |-|  |-----| 
# | |   | |    | |   
# | |   | |__ _| |_  
# \---| |----|_____| 
#
# 666666666666666666
#
# player6


import os, requests
from pocketsphinx import LiveSpeech

LAPTOP_IP = "192.168.1.XX" # <--- Your Laptop IP

# This starts the 'Always Listening' loop for the Wake Word
# Sensitivity 1e-20 is standard; lower is 'harder' to trigger
speech = LiveSpeech(keyphrase='Atlas', kws_threshold=1e-20)

print("--- Assistant Active: Say 'Computer' ---")

for phrase in speech:
    # If we are here, the Pi heard 'Computer'
    print("\n[ Wake Word Detected! ]")
    
    # 1. Record the actual command
    print("Listening for command...")
    os.system("arecord -D plughw:1,0 -d 5 -f S16_LE -r 16000 voice.wav > /dev/null 2>&1")
    
    # 2. Send to Laptop Brain
    print("Sending to Brain...")
    try:
        with open('voice.wav', 'rb') as f:
            r = requests.post(f"http://{LAPTOP_IP}:5000/process", files={'file': f})
        if r.status_code == 200:
            answer = r.json()['text']
            print(f"Assistant: {answer}")
            os.system(f"espeak '{answer}'")
    except Exception as e:
        print(f"Network error: {e}")
        
    print("\n--- Waiting for 'Computer' ---")
