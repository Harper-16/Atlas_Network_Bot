from flask import Flask, request, jsonify
from vosk import Model, KaldiRecognizer
import ollama
import wave
import json

app = Flask(__name__)
model = Model("vosk-model-small-en-us-0.15") # Path to your unzipped vosk model folder

@app.route('/process', methods=['POST'])
def process_audio():
    audio_file = request.files['file']
    audio_file.save("received.wav")

    # 1. STT with Vosk
    wf = wave.open("received.wav", "rb")
    rec = KaldiRecognizer(model, wf.getframerate())
    result = ""
    while True:
        data = wf.readframes(4000)
        if len(data) == 0: break
        if rec.AcceptWaveform(data): pass
    
    result = json.loads(rec.FinalResult())["text"]
    print(f"User said: {result}")

    # 2. LLM with Ollama
    if result:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': result}])
        ans = response['message']['content']
        return jsonify({"text": ans})
    return jsonify({"text": "I didn't hear anything."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
